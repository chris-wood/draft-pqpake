# Proof of concept

This directory contains a reference implementation of the protocols in
the three drafts of this repository, written in Python 3 (version 3.8 or later) using only
the standard library. It is slow, does not run in constant time, and is not
suitable for production use.

| Draft | Modules | Test vectors |
|---|---|---|
| draft-vos-cfrg-oquake | `kemeleon.py`, `ml_bua_skem.py`, `oquake.py` | `ml-bua-skem*`, `oquake-*` |
| draft-vos-cfrg-oquake-plus | `argon2.py`, `pwconf.py`, `oquake_plus.py` | `oquakeplus-*` |
| draft-vos-cfrg-cpaceoquake | `cpace.py`, `cpaceoquake.py`, `cpaceoquake_plus.py` | `cpaceoquake-*`, `cpaceoquakeplus-*` |

`params.py` holds the configurations of all three drafts, and `deps.py` the
components that they share.

- `make test` runs the self-tests of the modules.
- `make check` checks ML-KEM, X-Wing, CPace, HKDF, Argon2id, and TurboSHAKE256 against their
  published test vectors, downloading those of ML-KEM, X-Wing, and CPace once
  into `.cache/`.
- `make vectors` generates the test vectors of the specification into
  `vectors/`: one JSON file per configuration with vectors, `ml-bua-skem.json`,
  and a Markdown rendering of each vector, which the drafts include. It
  then checks that each vector can be reproduced from the randomness it lists.

In the test vectors, byte strings are encoded in hexadecimal, and the Kemeleon
randomness `kemeleon_m` of each polynomial is an integer in decimal.

`turboshake.py` implements TurboSHAKE256 (RFC 9861) in pure Python.

`argon2.py` implements Argon2id (RFC 9106) in pure Python, which takes
about half a minute per evaluation with the parameters of the configurations.

`mlkem.py`, `x25519.py`, and `xwing.py` are taken from the reference
specifications of FIPS 203 (https://github.com/bwesterb/draft-schwabe-cfrg-kyber)
and draft-connolly-cfrg-xwing-kem. Their headers list any modifications.
