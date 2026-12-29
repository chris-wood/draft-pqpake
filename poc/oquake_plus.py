from typing import Any, Tuple

from deps import AuthenticationError
from drbg import UnsafeDRBG
from oquake import oquake_init, oquake_respond, oquake_finish
from pwconf import Export, GenVerifier, GenVerifierMaterial, pwconf_challenge, pwconf_respond, pwconf_verify
from util import EncodePublicContext, assert_raises, wrap_print, to_hex


def oquakeplus_init(params, PRS: bytes, salt: bytes, U: bytes, S: bytes, rng) -> Tuple[Any, bytes]:
    (v, pw_secret) = GenVerifierMaterial(params.pwconf_params, PRS, salt, U, S)
    ctx, msg = oquake_init(params.oquake_params, v, EncodePublicContext(U, S), None, rng)
    return (ctx, pw_secret), msg


def oquakeplus_respond(params, v: bytes, U: bytes, S: bytes, aad: bytes, init_msg: bytes, pk: bytes, reg_secret: bytes, rng) -> Tuple[Any, bytes]:
    oquake_resp, SK, th = oquake_respond(params.oquake_params, v, EncodePublicContext(U, S), None, aad, init_msg, rng)
    state, challenge = pwconf_challenge(params.pwconf_params, SK, th, pk, reg_secret, rng)
    resp_msg = oquake_resp + challenge
    return state, resp_msg


def oquakeplus_finish(params, state: Any, resp_msg: bytes, aad: bytes, rng) -> Tuple[bytes, bytes, bytes, bytes]:
    (ctx, pw_secret) = state
    N = params.oquake_params.BUA_sKEM.Nct + params.oquake_params.Nkc
    (oquake_resp, challenge) = resp_msg[0:N], resp_msg[N:]

    SK, th = oquake_finish(params.oquake_params, ctx, oquake_resp, aad, rng)

    return pwconf_respond(params.pwconf_params, SK, th, pw_secret, challenge)


def oquakeplus_verify(state: Any, response: bytes) -> Tuple[bytes, bytes]:
    return pwconf_verify(state, response)


def run_OQUAKEPlus(params, rng: UnsafeDRBG):
    print("OQUAKE+")
    PRS = rng.random_bytes(16)
    U = rng.random_bytes(16)
    S = rng.random_bytes(16)
    aad = rng.random_bytes(16)

    # Registration
    salt = rng.random_bytes(32)
    v, pk, reg_secret, export_secret = GenVerifier(params.pwconf_params, PRS, salt, U, S, rng)

    # Online phase
    client_state, init_msg = oquakeplus_init(params, PRS, salt, U, S, rng)
    server_state, resp_msg = oquakeplus_respond(params, v, U, S, aad, init_msg, pk, reg_secret, rng)
    client_key, response, client_th, client_export_secret = oquakeplus_finish(params, client_state, resp_msg, aad, rng)
    server_key, server_th = oquakeplus_verify(server_state, response)
    assert (client_key, client_th) == (server_key, server_th)
    assert client_export_secret == export_secret
    # Export gives distinct keys for distinct labels and contexts, of any length.
    pp = params.pwconf_params
    assert Export(pp, export_secret, b"a", b"", 32) != Export(pp, export_secret, b"b", b"", 32)
    assert Export(pp, export_secret, b"a", b"", 32) != Export(pp, export_secret, b"a", b"c", 32)
    assert len(Export(pp, export_secret, b"a", b"", 100)) == 100

    wrap_print("PRS:", to_hex(PRS))
    wrap_print("U:", to_hex(U))
    wrap_print("S:", to_hex(S))
    wrap_print("aad:", to_hex(aad))
    wrap_print("salt:", to_hex(salt))
    wrap_print("init_msg:", to_hex(init_msg))
    wrap_print("resp_msg:", to_hex(resp_msg))
    wrap_print("response:", to_hex(response))
    wrap_print("key:", to_hex(server_key))
    wrap_print("th:", to_hex(server_th))
    print()


if __name__ == "__main__":
    from params import oquakeplus_params_default as params

    rng = UnsafeDRBG()
    run_OQUAKEPlus(params, rng)

    salt = rng.random_bytes(32)
    v, pk, reg_secret, export_secret = GenVerifier(params.pwconf_params, b"password", salt, b"U", b"S", rng)

    # A client with the wrong password fails password confirmation.
    client_state, init_msg = oquakeplus_init(params, b"other password", salt, b"U", b"S", rng)
    server_state, resp_msg = oquakeplus_respond(params, v, b"U", b"S", None, init_msg, pk, reg_secret, rng)
    assert_raises(AuthenticationError, oquakeplus_finish, params, client_state, resp_msg, None, rng)

    # A client and server with different aad fail password confirmation.
    client_state, init_msg = oquakeplus_init(params, b"password", salt, b"U", b"S", rng)
    server_state, resp_msg = oquakeplus_respond(params, v, b"U", b"S", b"aad", init_msg, pk, reg_secret, rng)
    assert_raises(AuthenticationError, oquakeplus_finish, params, client_state, resp_msg, b"other aad", rng)

    # The server rejects an incorrect confirmation value.
    client_state, init_msg = oquakeplus_init(params, b"password", salt, b"U", b"S", rng)
    server_state, resp_msg = oquakeplus_respond(params, v, b"U", b"S", None, init_msg, pk, reg_secret, rng)
    _, response, _, _ = oquakeplus_finish(params, client_state, resp_msg, None, rng)
    assert_raises(AuthenticationError, oquakeplus_verify, server_state, bytes(len(response)))

    # A challenge of the wrong length is rejected.
    client_state, init_msg = oquakeplus_init(params, b"password", salt, b"U", b"S", rng)
    server_state, resp_msg = oquakeplus_respond(params, v, b"U", b"S", None, init_msg, pk, reg_secret, rng)
    assert_raises(ValueError, oquakeplus_finish, params, client_state, resp_msg[:-1], None, rng)
