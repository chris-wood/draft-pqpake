#!/usr/local/bin/python3
# vim: syntax=python

def zero_bytes(n):
    return bytearray([0] * n)

def xor(a, b):
    if len(a) != len(b):
        assert len(a) == len(b), (len(a), len(b))
    c = bytearray(a)
    for i, v in enumerate(b):
        c[i] = c[i] ^ v
    return bytes(c)

def to_hex_string(octet_string):
    if isinstance(octet_string, str):
        return "".join("{:02x}".format(ord(c)) for c in octet_string)
    assert isinstance(octet_string, (bytes, bytearray))
    return "".join("{:02x}".format(c) for c in octet_string)

def to_hex(octet_string):
    if isinstance(octet_string, list):
        return ",".join([to_hex_string(x) for x in octet_string])
    return to_hex_string(octet_string)

to_bytes = lambda x: x if isinstance(x, bytes) else bytes(x, "utf-8")

def lv_encode(x):
    x = x or b""  # None is encoded as the empty string
    if len(x) > 65535:
        raise ValueError("lv_encode: input longer than 65535 bytes")
    return len(x).to_bytes(2, "big") + x

def lv_decode(x):
    if len(x) < 2 or int.from_bytes(x[0:2], "big") != len(x) - 2:
        raise ValueError("lv_decode: invalid length")
    return x[2:]

def EncodePublicContext(U=None, S=None, prev_th=None):
    # prev_th is set only by CPaceOQUAKE, to bind Stage 1's transcript hash into Stage 2.
    public_context = lv_encode(U) + lv_encode(S) + lv_encode(prev_th)
    if len(public_context) > 65535:
        raise ValueError("EncodePublicContext: output longer than 65535 bytes")
    return public_context

# When TRACE is a list, trace() appends (label, value) to it. The test vector
# generator uses this to list intermediate values of the protocols.
TRACE = None

def trace(label, value):
    if TRACE is not None:
        TRACE.append((label, value))

def assert_raises(exception, f, *args):
    # Used by the self-tests to check exceptional cases.
    try:
        f(*args)
    except exception:
        return
    raise AssertionError("expected " + exception.__name__)

def wrap_print(arg, *args):
    line_length = 69
    string = arg + " " + " ".join(args)
    for hunk in (string[0+i:line_length+i] for i in range(0, len(string), line_length)):
        if hunk and len(hunk.strip()) > 0:
            print(hunk)
