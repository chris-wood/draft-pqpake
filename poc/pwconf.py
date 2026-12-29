from typing import Any, Tuple

from deps import AuthenticationError, TH
from util import lv_encode, trace, xor


def GenVerifierMaterial(params, PRS: bytes, salt: bytes, U: bytes, S: bytes) -> Tuple[bytes, bytes]:
    ksf_input = params.KDF.Extract(params.DST + b"KSF", lv_encode(PRS) + lv_encode(U) + lv_encode(S))
    trace("ksf_input", ksf_input)
    material = params.KSF.Stretch(ksf_input, salt, params.Nv + params.Nsec)
    v = material[0:params.Nv]
    pw_secret = material[params.Nv:params.Nv + params.Nsec]
    trace("v", v)
    trace("pw_secret", pw_secret)
    return v, pw_secret


def DeriveKEMSeed(params, pw_secret: bytes, reg_secret: bytes) -> bytes:
    prk = params.KDF.Extract(pw_secret, params.DST + b"KEMSeed" + reg_secret)
    kem_seed = params.KDF.Expand(prk, params.DST + b"kem_seed", params.KEM.Nseed)
    return kem_seed


def DeriveExportSecret(params, pw_secret: bytes, reg_secret: bytes) -> bytes:
    export_salt = params.KDF.Expand(reg_secret, params.DST + b"ExportKey", len(params.KDF.Extract(b"", b"")))
    export_secret = params.KDF.Extract(export_salt, pw_secret)
    return export_secret


def Export(params, export_secret: bytes, label: bytes, context: bytes, L: int) -> bytes:
    return params.KDF.Expand(export_secret, params.DST + b"Export" + lv_encode(label) + lv_encode(context), L)


def GenVerifier(params, PRS: bytes, salt: bytes, U: bytes, S: bytes, rng) -> Tuple[bytes, bytes, bytes, bytes]:
    v, pw_secret = GenVerifierMaterial(params, PRS, salt, U, S)
    reg_secret = rng.random_bytes(32, "reg_secret")
    (sk, pk) = params.KEM.DeriveKeyPair(DeriveKEMSeed(params, pw_secret, reg_secret))
    export_secret = DeriveExportSecret(params, pw_secret, reg_secret)
    trace("pk", pk)
    trace("export_secret", export_secret)
    return v, pk, reg_secret, export_secret


def encode_registration(salt: bytes, v: bytes, pk: bytes, reg_secret: bytes, U: bytes, S: bytes) -> bytes:
    return salt + v + pk + reg_secret + lv_encode(U) + lv_encode(S)


def decode_registration(params, reg_msg: bytes) -> Tuple[bytes, bytes, bytes, bytes, bytes, bytes]:
    Nv, Npk = params.Nv, params.KEM.Npk
    if len(reg_msg) < 64 + Nv + Npk:
        raise ValueError("registration message has an invalid length")
    salt = reg_msg[0:32]
    v = reg_msg[32:32 + Nv]
    pk = reg_msg[32 + Nv:32 + Nv + Npk]
    reg_secret = reg_msg[32 + Nv + Npk:64 + Nv + Npk]
    identifiers = []
    rest = reg_msg[64 + Nv + Npk:]
    for _ in range(2):
        if len(rest) < 2 or len(rest) < 2 + int.from_bytes(rest[0:2], "big"):
            raise ValueError("registration message has an invalid length")
        L = int.from_bytes(rest[0:2], "big")
        identifiers.append(rest[2:2 + L])
        rest = rest[2 + L:]
    if rest:
        raise ValueError("registration message has an invalid length")
    U, S = identifiers
    return salt, v, pk, reg_secret, U, S


def pwconf_challenge(params, SK: bytes, th: bytes, pk: bytes, reg_secret: bytes, rng) -> Tuple[Any, bytes]:
    (k, c) = params.KEM.Encaps(pk, rng)
    trace("pc_k", k)
    r = params.KDF.Expand(SK, params.DST + b"OTP", params.KEM.Nct + 32)
    enc_c = xor(c + reg_secret, r)

    prk_pc = params.KDF.Extract(SK, params.DST + b"PC" + th + enc_c + k)
    client_confirm = params.KDF.Expand(prk_pc, params.DST + b"client_confirm", params.Nkc)
    server_confirm = params.KDF.Expand(prk_pc, params.DST + b"server_confirm", params.Nkc)
    server_key = params.KDF.Expand(prk_pc, params.DST + b"key", params.Nkey)

    th_out = TH(params.KDF, params.DST, b"PC", th, enc_c, client_confirm, server_confirm)
    challenge = enc_c + client_confirm

    return (server_confirm, server_key, th_out), challenge


def pwconf_respond(params, SK: bytes, th: bytes, pw_secret: bytes, challenge: bytes) -> Tuple[bytes, bytes, bytes, bytes]:
    Nct = params.KEM.Nct
    if len(challenge) != Nct + 32 + params.Nkc:
        raise ValueError("password confirmation challenge has an invalid length")
    (enc_c, client_confirm_target) = challenge[0:Nct + 32], challenge[Nct + 32:]

    r = params.KDF.Expand(SK, params.DST + b"OTP", Nct + 32)
    c_and_secret = xor(enc_c, r)
    c = c_and_secret[0:Nct]
    reg_secret = c_and_secret[Nct:Nct + 32]

    (sk, pk) = params.KEM.DeriveKeyPair(DeriveKEMSeed(params, pw_secret, reg_secret))

    # The KEMs of the configurations use implicit rejection, so decapsulating a
    # ciphertext of the correct length does not fail.
    k = params.KEM.Decaps(c, sk)
    trace("pc_k", k)

    prk_pc = params.KDF.Extract(SK, params.DST + b"PC" + th + enc_c + k)
    client_confirm = params.KDF.Expand(prk_pc, params.DST + b"client_confirm", params.Nkc)
    if client_confirm != client_confirm_target:
        raise AuthenticationError()

    server_confirm = params.KDF.Expand(prk_pc, params.DST + b"server_confirm", params.Nkc)
    client_key = params.KDF.Expand(prk_pc, params.DST + b"key", params.Nkey)
    th_out = TH(params.KDF, params.DST, b"PC", th, enc_c, client_confirm, server_confirm)
    # The export key is derived only once client_confirm has been verified.
    export_secret = DeriveExportSecret(params, pw_secret, reg_secret)
    trace("export_secret", export_secret)

    return client_key, server_confirm, th_out, export_secret


def pwconf_verify(state: Any, server_confirm_target: bytes) -> Tuple[bytes, bytes]:
    (server_confirm, server_key, th_out) = state
    if server_confirm != server_confirm_target:
        raise AuthenticationError()
    return server_key, th_out
