from typing import Any, Tuple

from cpaceoquake import cpaceoquake_init, cpaceoquake_initiator_finish, cpaceoquake_respond, cpaceoquake_responder_finish
from deps import AuthenticationError
from drbg import UnsafeDRBG
from pwconf import GenVerifier, GenVerifierMaterial, decode_registration, encode_registration, pwconf_challenge, pwconf_respond, pwconf_verify
from util import EncodePublicContext, assert_raises, to_hex, wrap_print


def cpaceoquakeplus_init(params, PRS: bytes, salt: bytes, U: bytes, S: bytes, rng) -> Tuple[Any, bytes]:
    (v, pw_secret) = GenVerifierMaterial(params.pwconf_params, PRS, salt, U, S)
    public_context = EncodePublicContext(U, S)
    ctx, msg = cpaceoquake_init(params.cpaceoquake_params, v, public_context, rng)
    return (ctx, v, pw_secret, public_context), msg


def cpaceoquakeplus_respond(params, v: bytes, U: bytes, S: bytes, init_msg: bytes, rng) -> Tuple[Any, bytes]:
    ctx, msg = cpaceoquake_respond(params.cpaceoquake_params, v, EncodePublicContext(U, S), init_msg, rng)
    return ctx, msg


def cpaceoquakeplus_initiator_continue(params, state: Any, msg2: bytes, aad: bytes, rng) -> Tuple[Any, bytes]:
    (ctx, v, pw_secret, public_context) = state
    SK, msg, th = cpaceoquake_initiator_finish(params.cpaceoquake_params, v, public_context, ctx, msg2, aad, rng)
    return (SK, th, pw_secret), msg


def cpaceoquakeplus_responder_continue(params, state: Any, msg3: bytes, aad: bytes, pk: bytes, reg_secret: bytes, rng) -> Tuple[Any, bytes]:
    SK, th = cpaceoquake_responder_finish(params.cpaceoquake_params, state, msg3, aad, rng)
    return pwconf_challenge(params.pwconf_params, SK, th, pk, reg_secret, rng)


def cpaceoquakeplus_initiator_finish(params, state: Any, msg4: bytes) -> Tuple[bytes, bytes, bytes, bytes]:
    (SK, th, pw_secret) = state
    return pwconf_respond(params.pwconf_params, SK, th, pw_secret, msg4)


def cpaceoquakeplus_responder_finish(state: Any, msg5: bytes) -> Tuple[bytes, bytes]:
    return pwconf_verify(state, msg5)


def run_CPaceOQUAKEPlus(params, rng: UnsafeDRBG):
    print("CPaceOQUAKE+")
    PRS = rng.random_bytes(16)
    U = rng.random_bytes(16)
    S = rng.random_bytes(16)
    aad = rng.random_bytes(16)

    # Registration
    salt = rng.random_bytes(32)
    v, pk, reg_secret, export_secret = GenVerifier(params.pwconf_params, PRS, salt, U, S, rng)
    reg_msg = encode_registration(salt, v, pk, reg_secret, U, S)

    # Online phase
    client_state, msg1 = cpaceoquakeplus_init(params, PRS, salt, U, S, rng)
    server_state, msg2 = cpaceoquakeplus_respond(params, v, U, S, msg1, rng)
    client_state, msg3 = cpaceoquakeplus_initiator_continue(params, client_state, msg2, aad, rng)
    server_state, msg4 = cpaceoquakeplus_responder_continue(params, server_state, msg3, aad, pk, reg_secret, rng)
    client_key, msg5, client_th, client_export_secret = cpaceoquakeplus_initiator_finish(params, client_state, msg4)
    server_key, server_th = cpaceoquakeplus_responder_finish(server_state, msg5)
    assert (client_key, client_th) == (server_key, server_th)
    assert client_export_secret == export_secret

    wrap_print("PRS:", to_hex(PRS))
    wrap_print("U:", to_hex(U))
    wrap_print("S:", to_hex(S))
    wrap_print("aad:", to_hex(aad))
    wrap_print("reg_msg:", to_hex(reg_msg))
    wrap_print("msg1:", to_hex(msg1))
    wrap_print("msg2:", to_hex(msg2))
    wrap_print("msg3:", to_hex(msg3))
    wrap_print("msg4:", to_hex(msg4))
    wrap_print("msg5:", to_hex(msg5))
    wrap_print("key:", to_hex(server_key))
    wrap_print("th:", to_hex(server_th))
    print()


if __name__ == "__main__":
    from params import cpaceoquakeplus_params_default as params

    rng = UnsafeDRBG()
    run_CPaceOQUAKEPlus(params, rng)

    salt = rng.random_bytes(32)
    v, pk, reg_secret, export_secret = GenVerifier(params.pwconf_params, b"password", salt, b"U", b"S", rng)

    # A client with the wrong password fails password confirmation.
    client_state, msg1 = cpaceoquakeplus_init(params, b"other password", salt, b"U", b"S", rng)
    server_state, msg2 = cpaceoquakeplus_respond(params, v, b"U", b"S", msg1, rng)
    client_state, msg3 = cpaceoquakeplus_initiator_continue(params, client_state, msg2, None, rng)
    server_state, msg4 = cpaceoquakeplus_responder_continue(params, server_state, msg3, None, pk, reg_secret, rng)
    assert_raises(AuthenticationError, cpaceoquakeplus_initiator_finish, params, client_state, msg4)

    # A client and server with different aad fail password confirmation.
    client_state, msg1 = cpaceoquakeplus_init(params, b"password", salt, b"U", b"S", rng)
    server_state, msg2 = cpaceoquakeplus_respond(params, v, b"U", b"S", msg1, rng)
    client_state, msg3 = cpaceoquakeplus_initiator_continue(params, client_state, msg2, b"aad", rng)
    server_state, msg4 = cpaceoquakeplus_responder_continue(params, server_state, msg3, b"other aad", pk, reg_secret, rng)
    assert_raises(AuthenticationError, cpaceoquakeplus_initiator_finish, params, client_state, msg4)

    # The server rejects an incorrect confirmation value.
    client_state, msg1 = cpaceoquakeplus_init(params, b"password", salt, b"U", b"S", rng)
    server_state, msg2 = cpaceoquakeplus_respond(params, v, b"U", b"S", msg1, rng)
    client_state, msg3 = cpaceoquakeplus_initiator_continue(params, client_state, msg2, None, rng)
    server_state, msg4 = cpaceoquakeplus_responder_continue(params, server_state, msg3, None, pk, reg_secret, rng)
    _, msg5, _, _ = cpaceoquakeplus_initiator_finish(params, client_state, msg4)
    assert_raises(AuthenticationError, cpaceoquakeplus_responder_finish, server_state, bytes(len(msg5)))

    # A challenge of the wrong length is rejected, and so are malformed registration messages.
    assert_raises(ValueError, cpaceoquakeplus_initiator_finish, params, client_state, msg4[:-1])
    reg_msg = encode_registration(salt, v, pk, reg_secret, b"U", b"S")
    assert decode_registration(params.pwconf_params, reg_msg) == (salt, v, pk, reg_secret, b"U", b"S")
    assert_raises(ValueError, decode_registration, params.pwconf_params, reg_msg[:-1])
    assert_raises(ValueError, decode_registration, params.pwconf_params, reg_msg + b"\x00")
