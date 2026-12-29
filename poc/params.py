import hashlib
from cpace import G_X25519, H_SHA512
from ml_bua_skem import MLBUASKEM768, MLBUASKEM1024
from deps import BUASKEM, KDF, KEM, KSF, MLKEM768, MLKEM1024, XWingKEM, HKDF, Argon2id, TurboSHAKE256KDF


# Common parameters of all configurations
Nv = 32
Nsec = 32
Nkc = 32
Nr = 64
Nkey = 32


class CPaceParameters:

    def __init__(self, G, H, KDF: KDF, DST: bytes):
        self.G = G
        self.H = H
        self.KDF = KDF
        self.DST = DST


class OQUAKEParameters:

    def __init__(self, BUA_sKEM: BUASKEM, KDF: KDF, DST: bytes, Nr: int, Nkc: int, Nkey: int):
        self.BUA_sKEM = BUA_sKEM
        self.KDF = KDF
        self.DST = DST
        self.Nr = Nr
        self.Nkc = Nkc
        self.Nkey = Nkey


class CPaceOQUAKEParameters:

    def __init__(self, cpace_params: CPaceParameters, oquake_params: OQUAKEParameters, KDF: KDF, DST: bytes, Nkey: int):
        self.cpace_params = cpace_params
        self.oquake_params = oquake_params
        self.KDF = KDF
        self.DST = DST
        self.Nkey = Nkey


class PasswordConfirmationParameters:

    def __init__(self, KEM: KEM, KDF: KDF, KSF: KSF, DST: bytes, Nv: int, Nsec: int, Nkc: int, Nkey: int):
        self.KEM = KEM
        self.KDF = KDF
        self.KSF = KSF
        self.DST = DST
        self.Nv = Nv
        self.Nsec = Nsec
        self.Nkc = Nkc
        self.Nkey = Nkey


class OQUAKEPlusParameters:

    def __init__(self, oquake_params: OQUAKEParameters, pwconf_params: PasswordConfirmationParameters):
        self.oquake_params = oquake_params
        self.pwconf_params = pwconf_params


class CPaceOQUAKEPlusParameters:

    def __init__(self, cpaceoquake_params: CPaceOQUAKEParameters, pwconf_params: PasswordConfirmationParameters):
        self.cpaceoquake_params = cpaceoquake_params
        self.pwconf_params = pwconf_params


# The following functions build the parameters of each protocol from its
# components. The DST of the outermost protocol applies throughout.

def oquake_configuration(BUA_sKEM: BUASKEM, DST: bytes, kdf=None) -> OQUAKEParameters:
    return OQUAKEParameters(BUA_sKEM, kdf or HKDF(hashlib.sha256), DST, Nr, Nkc, Nkey)


def cpaceoquake_configuration(G, H, BUA_sKEM: BUASKEM, DST: bytes) -> CPaceOQUAKEParameters:
    return CPaceOQUAKEParameters(CPaceParameters(G, H, HKDF(hashlib.sha256), DST),
                                 oquake_configuration(BUA_sKEM, DST), HKDF(hashlib.sha256), DST, Nkey)


# The KSF of all augmented configurations: the SECOND RECOMMENDED option of RFC 9106,
# Section 4, with m = 2^16 KiB, t = 3, and p = 4.
def pwconf_configuration(KEM: KEM, DST: bytes, kdf=None) -> PasswordConfirmationParameters:
    return PasswordConfirmationParameters(KEM, kdf or HKDF(hashlib.sha256), Argon2id(65536, 3, 4), DST, Nv, Nsec, Nkc, Nkey)


def oquakeplus_configuration(BUA_sKEM: BUASKEM, KEM: KEM, DST: bytes, kdf=None) -> OQUAKEPlusParameters:
    return OQUAKEPlusParameters(oquake_configuration(BUA_sKEM, DST, kdf), pwconf_configuration(KEM, DST, kdf))


def cpaceoquakeplus_configuration(G, H, BUA_sKEM: BUASKEM, KEM: KEM, DST: bytes) -> CPaceOQUAKEPlusParameters:
    return CPaceOQUAKEPlusParameters(cpaceoquake_configuration(G, H, BUA_sKEM, DST), pwconf_configuration(KEM, DST))


def DST(identifier: str) -> bytes:
    # The DST of a configuration is the SHA3-256 hash of its identifier
    return hashlib.sha3_256(identifier.encode("ascii")).digest()


# The configurations of the specification, by identifier. The configurations
# with P-384 are not implemented.
CONFIGURATIONS = {
    "oquake-mlbuaskem1024": oquake_configuration(
        MLBUASKEM1024(), DST("oquake-mlbuaskem1024")),
    "oquake-mlbuaskem768": oquake_configuration(
        MLBUASKEM768(), DST("oquake-mlbuaskem768")),
    "oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4": oquakeplus_configuration(
        MLBUASKEM1024(), MLKEM1024(), DST("oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4")),
    "oquakeplus-mlbuaskem768-mlkem768-argon2id-m65536-t3-p4": oquakeplus_configuration(
        MLBUASKEM768(), MLKEM768(), DST("oquakeplus-mlbuaskem768-mlkem768-argon2id-m65536-t3-p4")),
    "cpaceoquake-x25519-mlbuaskem1024": cpaceoquake_configuration(
        G_X25519(), H_SHA512(), MLBUASKEM1024(), DST("cpaceoquake-x25519-mlbuaskem1024")),
    "cpaceoquake-x25519-mlbuaskem768": cpaceoquake_configuration(
        G_X25519(), H_SHA512(), MLBUASKEM768(), DST("cpaceoquake-x25519-mlbuaskem768")),
    "cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4": cpaceoquakeplus_configuration(
        G_X25519(), H_SHA512(), MLBUASKEM1024(), XWingKEM(), DST("cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4")),
    "cpaceoquakeplus-x25519-mlbuaskem768-xwing-argon2id-m65536-t3-p4": cpaceoquakeplus_configuration(
        G_X25519(), H_SHA512(), MLBUASKEM768(), XWingKEM(), DST("cpaceoquakeplus-x25519-mlbuaskem768-xwing-argon2id-m65536-t3-p4")),
    # Configurations that use the TurboSHAKE256-based KDF in place of HKDF-SHA-256
    "oquake-mlbuaskem1024-turboshake256": oquake_configuration(
        MLBUASKEM1024(), DST("oquake-mlbuaskem1024-turboshake256"), TurboSHAKE256KDF()),
    "oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4-turboshake256": oquakeplus_configuration(
        MLBUASKEM1024(), MLKEM1024(), DST("oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4-turboshake256"),
        TurboSHAKE256KDF()),
}

# The preferred configuration of each protocol
oquake_params_default = CONFIGURATIONS["oquake-mlbuaskem1024"]
oquakeplus_params_default = CONFIGURATIONS["oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4"]
cpaceoquake_params_default = CONFIGURATIONS["cpaceoquake-x25519-mlbuaskem1024"]
cpaceoquakeplus_params_default = CONFIGURATIONS["cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4"]
cpace_params_default = cpaceoquake_params_default.cpace_params


if __name__ == "__main__":
    from drbg import UnsafeDRBG
    from oquake import run_OQUAKE
    from oquake_plus import run_OQUAKEPlus
    from cpaceoquake import run_CPaceOQUAKE
    from cpaceoquake_plus import run_CPaceOQUAKEPlus

    # Run each protocol once in each configuration.
    rng = UnsafeDRBG()
    for identifier, params in CONFIGURATIONS.items():
        print(identifier)
        if isinstance(params, OQUAKEParameters):
            run_OQUAKE(params, rng)
        elif isinstance(params, OQUAKEPlusParameters):
            run_OQUAKEPlus(params, rng)
        elif isinstance(params, CPaceOQUAKEParameters):
            run_CPaceOQUAKE(params, rng, rng.random_bytes(16))
        else:
            run_CPaceOQUAKEPlus(params, rng)
