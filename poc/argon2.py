# Argon2id (RFC 9106), version 0x13, in pure Python. It is slow and does not
# run in constant time; it is only meant for generating test vectors.

import hashlib
from array import array

MASK64 = 0xFFFFFFFFFFFFFFFF
MASK32 = 0xFFFFFFFF
SYNC_POINTS = 4


def le32(x):
    return x.to_bytes(4, "little")


def blake2b_long(data: bytes, T: int) -> bytes:
    """The variable-length hash function H' of RFC 9106, Section 3.3."""
    if T <= 64:
        return hashlib.blake2b(le32(T) + data, digest_size=T).digest()
    r = -(-T // 32) - 2
    V = hashlib.blake2b(le32(T) + data, digest_size=64).digest()
    out = [V[:32]]
    for _ in range(1, r):
        V = hashlib.blake2b(V, digest_size=64).digest()
        out.append(V[:32])
    out.append(hashlib.blake2b(V, digest_size=T - 32 * r).digest())
    return b"".join(out)


def _P(v, i0, i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, i13, i14, i15):
    # The permutation P of RFC 9106, Section 3.6, applied in place to the 16
    # words of v at the given indices.
    idx = (i0, i1, i2, i3, i4, i5, i6, i7, i8, i9, i10, i11, i12, i13, i14, i15)
    w = [v[i] for i in idx]
    for a, b, c, d in ((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
                       (0, 5, 10, 15), (1, 6, 11, 12), (2, 7, 8, 13), (3, 4, 9, 14)):
        A, B, C, D = w[a], w[b], w[c], w[d]
        A = (A + B + 2 * (A & MASK32) * (B & MASK32)) & MASK64
        D ^= A
        D = ((D >> 32) | (D << 32)) & MASK64
        C = (C + D + 2 * (C & MASK32) * (D & MASK32)) & MASK64
        B ^= C
        B = ((B >> 24) | (B << 40)) & MASK64
        A = (A + B + 2 * (A & MASK32) * (B & MASK32)) & MASK64
        D ^= A
        D = ((D >> 16) | (D << 48)) & MASK64
        C = (C + D + 2 * (C & MASK32) * (D & MASK32)) & MASK64
        B ^= C
        B = ((B >> 63) | (B << 1)) & MASK64
        w[a], w[b], w[c], w[d] = A, B, C, D
    for i, x in zip(idx, w):
        v[i] = x


_ROWS = [tuple(range(16 * i, 16 * i + 16)) for i in range(8)]
_COLS = [tuple(2 * j + 16 * k + e for k in range(8) for e in (0, 1)) for j in range(8)]


def _G(X, Y):
    """The compression function G of RFC 9106, Section 3.5, on lists of 128 words."""
    R = [x ^ y for x, y in zip(X, Y)]
    Q = R[:]
    for row in _ROWS:
        _P(Q, *row)
    for col in _COLS:
        _P(Q, *col)
    return [q ^ r for q, r in zip(Q, R)]


def _block_from_bytes(b: bytes):
    return list(array("Q", b))


def _block_to_bytes(w) -> bytes:
    return array("Q", w).tobytes()


def argon2id(P: bytes, S: bytes, p: int, T: int, m: int, t: int, K: bytes = b"", X: bytes = b"") -> bytes:
    """Argon2id with parallelism p, tag length T, memory m in KiB, and t passes."""
    assert array("Q").itemsize == 8 and array("Q", [1]).tobytes()[0] == 1  # 64-bit little-endian words
    y, v = 2, 0x13
    H0 = hashlib.blake2b(le32(p) + le32(T) + le32(m) + le32(t) + le32(v) + le32(y) +
                         le32(len(P)) + P + le32(len(S)) + S + le32(len(K)) + K +
                         le32(len(X)) + X, digest_size=64).digest()
    m_ = 4 * p * (m // (4 * p))
    q = m_ // p
    seg = q // SYNC_POINTS

    B = [[None] * q for _ in range(p)]
    for lane in range(p):
        B[lane][0] = array("Q", blake2b_long(H0 + le32(0) + le32(lane), 1024))
        B[lane][1] = array("Q", blake2b_long(H0 + le32(1) + le32(lane), 1024))
    zero = [0] * 128

    for r in range(t):
        for sl in range(SYNC_POINTS):
            data_independent = (r == 0 and sl < 2)
            for lane in range(p):
                if data_independent:
                    counter = 0
                    addresses = None
                start_j = 2 if (r == 0 and sl == 0) else 0
                if data_independent and start_j:
                    counter += 1
                    inp = [r, lane, sl, m_, t, y, counter] + [0] * 121
                    addresses = _G(zero, _G(zero, inp))
                prev = B[lane][(sl * seg + start_j - 1) % q]
                prev_l = list(prev)
                for j in range(start_j, seg):
                    col = sl * seg + j
                    if data_independent:
                        if j % 128 == 0:
                            counter += 1
                            inp = [r, lane, sl, m_, t, y, counter] + [0] * 121
                            addresses = _G(zero, _G(zero, inp))
                        rand = addresses[j % 128]
                    else:
                        rand = prev_l[0]
                    J1, J2 = rand & MASK32, rand >> 32
                    ref_lane = lane if (r == 0 and sl == 0) else J2 % p
                    same = ref_lane == lane
                    if r == 0:
                        area = (sl * seg + j - 1) if same else (sl * seg - (1 if j == 0 else 0))
                        start = 0
                    else:
                        area = (q - seg + j - 1) if same else (q - seg - (1 if j == 0 else 0))
                        start = ((sl + 1) * seg) % q
                    x = (J1 * J1) >> 32
                    yy = (area * x) >> 32
                    ref_col = (start + area - 1 - yy) % q
                    new = _G(prev_l, list(B[ref_lane][ref_col]))
                    if r > 0:
                        new = [a ^ b for a, b in zip(new, B[lane][col])]
                    B[lane][col] = array("Q", new)
                    prev_l = new
    C = list(B[0][q - 1])
    for lane in range(1, p):
        C = [a ^ b for a, b in zip(C, B[lane][q - 1])]
    return blake2b_long(_block_to_bytes(C), T)


if __name__ == "__main__":
    # Test vector of RFC 9106, Section 5.3
    tag = argon2id(b"\x01" * 32, b"\x02" * 16, 4, 32, 32, 3, b"\x03" * 8, b"\x04" * 12)
    assert tag.hex() == "0d640df58d78766c08c037a34a8b53c9d01ef0452d75b65eb52520e96b01e659", tag.hex()
    print("Argon2id test vector of RFC 9106 passed")
