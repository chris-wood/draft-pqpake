# TurboSHAKE256 (RFC 9861) in pure Python, built on Keccak-p[1600, 12]. It is
# slow and only meant for generating test vectors.

RATE = 136  # bytes, for TurboSHAKE256

_RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
_ROT = [
    [0, 36, 3, 41, 18],
    [1, 44, 10, 45, 2],
    [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56],
    [27, 20, 39, 8, 14],
]
M64 = (1 << 64) - 1


def _rol(x, n):
    return ((x << n) | (x >> (64 - n))) & M64 if n else x


def keccak_p1600_12(lanes):
    """Keccak-p[1600, 12] on 25 lanes, lanes[x + 5 * y], i.e., the last 12 rounds of Keccak-f[1600]."""
    A = [[lanes[x + 5 * y] for y in range(5)] for x in range(5)]
    for rc in _RC[12:]:
        C = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]
        D = [C[(x - 1) % 5] ^ _rol(C[(x + 1) % 5], 1) for x in range(5)]
        A = [[A[x][y] ^ D[x] for y in range(5)] for x in range(5)]
        B = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5):
                B[y][(2 * x + 3 * y) % 5] = _rol(A[x][y], _ROT[x][y])
        A = [[B[x][y] ^ ((~B[(x + 1) % 5][y]) & B[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
        A[0][0] ^= rc
    return [A[x][y] for y in range(5) for x in range(5)]


def turboshake256(M: bytes, D: int, L: int) -> bytes:
    assert 0x01 <= D <= 0x7F
    data = bytearray(M) + bytes([D])
    data += bytes((-len(data)) % RATE)
    data[-1] ^= 0x80
    state = [0] * 25
    for off in range(0, len(data), RATE):
        block = data[off:off + RATE]
        for i in range(RATE // 8):
            state[i] ^= int.from_bytes(block[8 * i:8 * i + 8], "little")
        state = keccak_p1600_12(state)
    out = bytearray()
    while True:
        out += b"".join(state[i].to_bytes(8, "little") for i in range(RATE // 8))
        if len(out) >= L:
            return bytes(out[:L])
        state = keccak_p1600_12(state)


def ptn(n):
    return bytes(i % 0xFB for i in range(n))


# Test vectors of RFC 9861, Section 5: (M, D, L, expected output, or its last 32 bytes)
TEST_VECTORS = [
    (b"", 0x1F, 64, "367a329dafea871c7802ec67f905ae13c57695dc2c6663c61035f59a18f8e7db"
                    "11edc0e12e91ea60eb6b32df06dd7f002fbafabb6e13ec1cc20d995547600db0"),
    (b"", 0x1F, 10032, "abefa11630c661269249742685ec082f207265dccf2f43534e9c61ba0c9d1d75"),
    (ptn(17), 0x1F, 64, "b3bab0300e6a191fbe6137939835923578794ea54843f5011090fa2f3780a9e5"
                        "cb22c59d78b40a0fbff9e672c0fbe0970bd2c845091c6044d687054da5d8e9c7"),
    (ptn(17 ** 2), 0x1F, 64, "66b810db8e90780424c0847372fdc95710882fde31c6df75beb9d4cd9305cfca"
                             "e35e7b83e8b7e6eb4b78605880116316fe2c078a09b94ad7b8213c0a738b65c0"),
    (b"\xff\xff\xff", 0x01, 64, "d21c6fbbf587fa2282f29aea620175fb0257413af78a0b1b2a87419ce031d933"
                                "ae7a4d383327a8a17641a34f8a1d1003ad7da6b72dba84bb62fef28f62f12424"),
    (b"\xff", 0x06, 64, "738d7b4e37d18b7f22ad1b5313e357e3dd7d07056a26a303c433fa3533455280"
                        "f4f5a7d4f700efb437fe6d281405e07be32a0a972e22e63adc1b090daefe004b"),
]


if __name__ == "__main__":
    for M, D, L, expected in TEST_VECTORS:
        out = turboshake256(M, D, L)
        assert out.hex()[-len(expected):] == expected, (len(M), D, L, out.hex()[-64:])
    print("TurboSHAKE256 test vectors of RFC 9861 passed")
