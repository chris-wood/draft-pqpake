from typing import Any, Tuple

from drbg import UnsafeDRBG
from util import EncodePublicContext, assert_raises, trace, wrap_print, to_hex
from cpace import cpace_init, cpace_respond, cpace_finish, run_CPace
from oquake import oquake_init, oquake_respond, oquake_finish, run_OQUAKE
from deps import CPaceError


def Ny(params) -> int:
    # The length of an encoded group element, which for X25519 is field_size_bytes
    return params.cpace_params.G.field_size_bytes


def decode_cpaceoquake_resp(params, resp_msg: bytes) -> Tuple[bytes, bytes]:
    if len(resp_msg) < Ny(params):
        raise ValueError("CPaceOQUAKE responder message has an invalid length")
    return resp_msg[0:Ny(params)], resp_msg[Ny(params):]


def cpaceoquake_init(params, PRS: bytes, public_context: bytes, rng) -> Tuple[Any, bytes]:
    ctx1, Ya = cpace_init(params.cpace_params, PRS, public_context, rng)
    return ctx1, Ya


def cpaceoquake_respond(params, PRS: bytes, public_context: bytes, init_msg: bytes, rng) -> Tuple[Any, bytes]:
    Ya = init_msg
    if len(Ya) != Ny(params):
        raise ValueError("CPaceOQUAKE initiator message has an invalid length")

    key1, Yb, th1 = cpace_respond(params.cpace_params, PRS, public_context, Ya, rng)
    public_context2 = EncodePublicContext(prev_th=th1)
    ctx2, oquake_init_msg = oquake_init(params.oquake_params, PRS, public_context2, key1, rng)

    resp_msg = Yb + oquake_init_msg

    return (ctx2, key1), resp_msg


def cpaceoquake_initiator_finish(params, PRS: bytes, public_context: bytes, state: Any, resp_msg: bytes, aad: bytes, rng) -> Tuple[bytes, bytes, bytes]:
    ctx1 = state
    (Yb, oquake_init_msg) = decode_cpaceoquake_resp(params, resp_msg)

    key1, th1 = cpace_finish(params.cpace_params, ctx1, public_context, Yb)
    public_context2 = EncodePublicContext(prev_th=th1)
    msg, key2, th2 = oquake_respond(params.oquake_params, PRS, public_context2, key1, aad, oquake_init_msg, rng)

    client_key = params.KDF.DeriveKey(key2, params.DST + b"CPaceOQUAKE" + th2 + key1,
                                      params.DST + b"key", params.Nkey)
    trace("cpaceoquake_key", client_key)

    return client_key, msg, th2


def cpaceoquake_responder_finish(params, state: Any, msg3: bytes, aad: bytes, rng) -> Tuple[bytes, bytes]:
    (ctx2, key1) = state
    key2, th2 = oquake_finish(params.oquake_params, ctx2, msg3, aad, rng)

    server_key = params.KDF.DeriveKey(key2, params.DST + b"CPaceOQUAKE" + th2 + key1,
                                      params.DST + b"key", params.Nkey)
    trace("cpaceoquake_key", server_key)

    return server_key, th2


def run_CPaceOQUAKE(params, rng: UnsafeDRBG, aad):
    print("CPaceOQUAKE" if aad is not None else "CPaceOQUAKE - no aad")
    PRS = rng.random_bytes(16)
    public_context = EncodePublicContext(rng.random_bytes(16), rng.random_bytes(16))

    client_state, init_msg = cpaceoquake_init(params, PRS, public_context, rng)
    server_state, resp_msg = cpaceoquake_respond(params, PRS, public_context, init_msg, rng)
    client_key, finish_msg, client_th = cpaceoquake_initiator_finish(params, PRS, public_context, client_state, resp_msg, aad, rng)
    server_key, server_th = cpaceoquake_responder_finish(params, server_state, finish_msg, aad, rng)
    assert (client_key, client_th) == (server_key, server_th)

    wrap_print("PRS:", to_hex(PRS))
    wrap_print("public_context:", to_hex(public_context))
    wrap_print("aad:", to_hex(aad or b""))
    wrap_print("init_msg:", to_hex(init_msg))
    wrap_print("resp_msg:", to_hex(resp_msg))
    wrap_print("finish_msg:", to_hex(finish_msg))
    wrap_print("key:", to_hex(server_key))
    wrap_print("th:", to_hex(server_th))
    print()


if __name__ == "__main__":
    from params import cpace_params_default, oquake_params_default, cpaceoquake_params_default as params

    rng = UnsafeDRBG()
    run_CPace(cpace_params_default, rng)
    run_OQUAKE(oquake_params_default, rng)
    run_CPaceOQUAKE(params, rng, rng.random_bytes(16))
    run_CPaceOQUAKE(params, rng, None)

    # With different passwords, both parties obtain unrelated keys.
    client_state, init_msg = cpaceoquake_init(params, b"password", EncodePublicContext(), rng)
    server_state, resp_msg = cpaceoquake_respond(params, b"other password", EncodePublicContext(), init_msg, rng)
    client_key, finish_msg, _ = cpaceoquake_initiator_finish(params, b"password", EncodePublicContext(), client_state, resp_msg, None, rng)
    server_key, _ = cpaceoquake_responder_finish(params, server_state, finish_msg, None, rng)
    assert client_key != server_key

    # With different aad, both parties obtain unrelated keys.
    client_state, init_msg = cpaceoquake_init(params, b"password", EncodePublicContext(), rng)
    server_state, resp_msg = cpaceoquake_respond(params, b"password", EncodePublicContext(), init_msg, rng)
    client_key, finish_msg, _ = cpaceoquake_initiator_finish(params, b"password", EncodePublicContext(), client_state, resp_msg, b"aad", rng)
    assert cpaceoquake_responder_finish(params, server_state, finish_msg, b"other aad", rng)[0] != client_key
    assert cpaceoquake_responder_finish(params, server_state, finish_msg, b"aad", rng)[0] == client_key

    # Messages of the wrong length are rejected, and so is the neutral element as Ya or Yb.
    neutral = params.cpace_params.G.I
    assert_raises(ValueError, cpaceoquake_respond, params, b"password", EncodePublicContext(), init_msg[:-1], rng)
    assert_raises(CPaceError, cpaceoquake_respond, params, b"password", EncodePublicContext(), neutral, rng)
    assert_raises(ValueError, cpaceoquake_initiator_finish, params, b"password", EncodePublicContext(), client_state, resp_msg[:-1], None, rng)
    assert_raises(CPaceError, cpaceoquake_initiator_finish, params, b"password", EncodePublicContext(), client_state,
                  neutral + resp_msg[len(neutral):], None, rng)
    assert_raises(ValueError, cpaceoquake_responder_finish, params, server_state, finish_msg + b"\x00", None, rng)
