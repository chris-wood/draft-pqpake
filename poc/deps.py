from abc import ABC, abstractmethod
import hmac
import hashlib
import math
import functools
from typing import Tuple
from util import lv_encode
from xwing import GenerateKeyPairDerand, EncapsulateDerand, Decapsulate
import mlkem
import argon2
import turboshake


class KEM(ABC):
    """KEM with key derivation from a seed, used for password confirmation."""

    def __init__(self, name, Nseed, Nct, Npk):
        self.name = name
        self.Nseed = Nseed
        self.Nct = Nct
        self.Npk = Npk

    @abstractmethod
    def DeriveKeyPair(self, seed: bytes) -> Tuple[bytes, bytes]:
        """Returns (sk, pk)."""
        pass

    @abstractmethod
    def Encaps(self, pk: bytes, rng) -> Tuple[bytes, bytes]:
        """Returns (k, ct)."""
        pass

    @abstractmethod
    def Decaps(self, ct: bytes, sk: bytes) -> bytes:
        pass


class BUASKEM(ABC):
    """Splittable binary KEM with uniform public keys and anonymous ciphertexts."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def KeyGen(self, rng) -> Tuple[bytes, bytes]:
        """Returns (sk, pk)."""
        pass

    @abstractmethod
    def Split(self, pk: bytes) -> Tuple[bytes, bytes]:
        """Returns (ut, rho)."""
        pass

    @abstractmethod
    def Combine(self, ut: bytes, rho: bytes) -> bytes:
        pass

    @abstractmethod
    def Encaps(self, pk: bytes, rng) -> Tuple[bytes, bytes]:
        """Returns (k, ct)."""
        pass

    @abstractmethod
    def Decaps(self, ct: bytes, sk: bytes) -> bytes:
        pass


class MLKEM(KEM):

    def __init__(self, name, params):
        super().__init__(name, 64, 32 * (params.du * params.k + params.dv), 384 * params.k + 32)
        self.params = params

    def DeriveKeyPair(self, seed):
        # KeyGen_internal(seed[0:32], seed[32:64])
        (ek, dk) = mlkem.KeyGen(seed, self.params)
        return dk, ek

    def Encaps(self, pk, rng):
        (ct, k) = mlkem.Enc(pk, rng.random_bytes(32, "kem_encaps_m"), self.params)
        return k, ct

    def Decaps(self, ct, sk):
        return mlkem.Dec(sk, ct, self.params)


class MLKEM768(MLKEM):

    def __init__(self):
        super().__init__("ML-KEM-768", mlkem.params768)


class MLKEM1024(MLKEM):

    def __init__(self):
        super().__init__("ML-KEM-1024", mlkem.params1024)


class XWingKEM(KEM):

    def __init__(self):
        super().__init__("X-Wing", 32, 1120, 1216)

    def DeriveKeyPair(self, seed):
        return GenerateKeyPairDerand(seed)

    def Encaps(self, pk, rng):
        return EncapsulateDerand(pk, rng.random_bytes(64, "kem_encaps_eseed"))

    def Decaps(self, ct, sk):
        return Decapsulate(ct, sk)


class KDF(ABC):
    """The KDF interface that the protocols call: Extract, Expand, and DeriveKey.

    A two-stage KDF, such as HKDF, implements Extract and Expand, and DeriveKey
    is Expand(Extract(salt, ikm), info, L). A one-stage KDF implements a single
    function Derive(ikm, L), and all three functions are one call of it; see
    OneStageKDF."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def Extract(self, salt: bytes, ikm: bytes) -> bytes:
        pass

    @abstractmethod
    def Expand(self, prk: bytes, info: bytes, L: int) -> bytes:
        pass

    def DeriveKey(self, salt: bytes, ikm: bytes, info: bytes, L: int) -> bytes:
        return self.Expand(self.Extract(salt, ikm), info, L)


class HKDF(KDF):

    def __init__(self, fast_hash):
        KDF.__init__(self, "HKDF-" + fast_hash().name.upper())
        self.hash = fast_hash
        self.Nx = fast_hash().digest_size

    def Extract(self, salt, ikm):
        return hmac.digest(salt, ikm, self.hash)

    def Expand(self, prk, info, L):
        # https://tools.ietf.org/html/rfc5869
        # N = ceil(L/HashLen)
        # T = T(1) | T(2) | T(3) | ... | T(N)
        # OKM = first L octets of T
        hash_length = self.hash().digest_size
        N = math.ceil(L / hash_length)
        Ts = [bytes(bytearray([]))]
        for i in range(N):
            Ts.append(hmac.digest(
                prk, Ts[i] + info + int(i+1).to_bytes(1, 'big'), self.hash))

        def concat(a, b):
            return a + b
        T = functools.reduce(concat, map(lambda c: c, Ts))
        return T[0:L]


class OneStageKDF(KDF):
    """A one-stage KDF, given by a single function Derive(ikm, L), as in HPKE.
    Each of Extract, Expand, and DeriveKey is one call of Derive:

    DeriveKey(salt, ikm, info, L) = Derive(lv_encode(salt) || lv_encode(info) || I2OSP(L, 2) || ikm, L)
    Extract(salt, ikm) = DeriveKey(salt, ikm, "", Nx)
    Expand(prk, info, L) = DeriveKey(prk, "", info, L)"""

    @abstractmethod
    def Derive(self, ikm: bytes, L: int) -> bytes:
        pass

    def DeriveKey(self, salt, ikm, info, L):
        if L > 65535:
            raise ValueError("DeriveKey: L larger than 65535")
        return self.Derive(lv_encode(salt) + lv_encode(info) + L.to_bytes(2, "big") + ikm, L)

    def Extract(self, salt, ikm):
        return self.DeriveKey(salt, ikm, b"", self.Nx)

    def Expand(self, prk, info, L):
        return self.DeriveKey(prk, b"", info, L)


class TurboSHAKE256KDF(OneStageKDF):
    """The one-stage KDF built on TurboSHAKE256 (RFC 9861), with Nx = 32:
    Derive(ikm, L) = TurboSHAKE256(M = ikm, D = 0x1F, L), as in HPKE."""

    Nx = 32

    def __init__(self):
        KDF.__init__(self, "KDF-TurboSHAKE256")

    def Derive(self, ikm, L):
        return turboshake.turboshake256(ikm, 0x1F, L)


def TH(KDF: KDF, DST: bytes, label: bytes, *fields: bytes) -> bytes:
    """The transcript hash TH, computed with the KDF and DST of the configuration."""
    return KDF.Extract(DST + b"TH-" + label, b"".join(lv_encode(f) for f in fields))


class AuthenticationError(Exception):
    """Password confirmation failed at the client or server."""
    pass


class CPaceError(Exception):
    """An invalid value, such as a point that yields the group identity, was encountered in CPace."""
    pass


class MAC(object):

    def __init__(self, name):
        self.name = name
    
    def mac(self, key, input):
        raise Exception("Not implemented")


class HMAC(MAC):

    def __init__(self, fast_hash):
        MAC.__init__(self, "HMAC-" + fast_hash().name.upper())
        self.hash = fast_hash

    def output_size(self):
        return self.hash().digest_size

    def mac(self, key, input):
        return hmac.digest(key, input, self.hash)


class KSF(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def Stretch(self, msg: bytes, salt: bytes, length: int) -> bytes:
        pass


class Argon2id(KSF):
    """Argon2id (RFC 9106) with memory m in KiB, t passes, and p lanes, and with
    the message as the password P, no secret K, and no associated data X."""

    def __init__(self, m, t, p):
        super().__init__("Argon2id")
        self.m = m
        self.t = t
        self.p = p

    @functools.lru_cache(maxsize=None)
    def Stretch(self, msg: bytes, salt: bytes, length: int) -> bytes:
        # The cache only saves time when generating test vectors.
        return argon2.argon2id(msg, salt, self.p, length, self.m, self.t)
