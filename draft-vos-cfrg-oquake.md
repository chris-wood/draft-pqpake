---
title: "OQUAKE: A Post-Quantum Password-Authenticated Key Exchange"
abbrev: "OQUAKE"
category: info

docname: draft-vos-cfrg-oquake-latest
submissiontype: IRTF
v: 3
number:
date:
venue:
  group: CFRG
  type: Crypto Forum Research Group
  mail: cfrg@ietf.org
  arch: https://mailarchive.ietf.org/arch/browse/cfrg/
  github: chris-wood/draft-pqpake

author:
 -
    ins: J. Vos
    name: Jelle Vos
    organization: Apple, Inc.
    email: jelle_v_vos@apple.com
 -
    ins: S. Jarecki
    name: Stanislaw Jarecki
    organization: University of California, Irvine
    email: sjarecki@ics.uci.edu
 -
    ins: C. A. Wood
    name: Christopher A. Wood
    organization: Cloudflare
    email: caw@heapingbits.net


normative:
  FIPS202:
    title: "SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions"
    target: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.202.pdf
    date: Aug, 2015
    author:
      -
        org: National Institute of Standards and Technology (NIST)
  FIPS203:
    title: "Module-Lattice-Based Key-Encapsulation Mechanism Standard"
    target: https://csrc.nist.gov/pubs/fips/203/final
    date: Aug, 2024
    author:
      -
        org: National Institute of Standards and Technology (NIST)

informative:
  OQUAKE-PLUS:
    title: "OQUAKE+: An Augmented Post-Quantum Password-Authenticated Key Exchange"
    target: https://datatracker.ietf.org/doc/draft-vos-cfrg-oquake-plus/
    date: false
    seriesinfo:
      Internet-Draft: draft-vos-cfrg-oquake-plus-latest
    author:
      -
        ins: J. Vos
        name: Jelle Vos
      -
        ins: S. Jarecki
        name: Stanislaw Jarecki
      -
        ins: C. A. Wood
        name: Christopher A. Wood
  CPACEOQUAKE:
    title: "CPaceOQUAKE and CPaceOQUAKE+: Hybrid Post-Quantum Password-Authenticated Key Exchange"
    target: https://datatracker.ietf.org/doc/draft-vos-cfrg-cpaceoquake/
    date: false
    seriesinfo:
      Internet-Draft: draft-vos-cfrg-cpaceoquake-latest
    author:
      -
        ins: J. Vos
        name: Jelle Vos
      -
        ins: S. Jarecki
        name: Stanislaw Jarecki
      -
        ins: C. A. Wood
        name: Christopher A. Wood
  ABJ25:
    title: "NoIC: PAKE from KEM without Ideal Ciphers"
    target: https://eprint.iacr.org/2025/231
    author:
      -
        name: Afonso Arriaga
      -
        name: Manuel Barbosa
      -
        name: Stanislaw Jarecki
  TEMPO:
    title: "Tempo: ML-KEM to PAKE Compiler Resilient to Timing Attacks"
    target: https://eprint.iacr.org/2025/1399
    author:
      -
        name: Afonso Arriaga
      -
        name: Manuel Barbosa
      -
        name: Stanislaw Jarecki
  VJWYMS25:
    title: A Hybrid Asymmetric Password-Authenticated Key Exchange in the Random Oracle Model
    target: https://eprint.iacr.org/2025/1343
    author:
      -
        name: Jelle Vos
      -
        name: Stanislaw Jarecki
      -
        name: Christopher A. Wood
      -
        name: Cathie Yun
      -
        name: Steve Myers
      -
        name: Yannick Sierra
  BJ26:
    title: "Natural Barriers to Quantum Extraction: On the Post-Quantum (In)security of (O)EKE and Masny-Rindal OT"
    target: https://eprint.iacr.org/2026/2280
    author:
      -
        name: James Bartusek
      -
        name: Jake Januzelli
  ES21:
    title: "The 'quantum annoying' property of password-authenticated key exchange protocols"
    target: https://eprint.iacr.org/2021/696
    author:
      -
        name: Edward Eaton
      -
        name: Douglas Stebila
  AS22:
    title: "Quantum Augmented Dual Attack"
    target: https://eprint.iacr.org/2022/656
    author:
      -
        name: Martin R. Albrecht
      -
        name: Yixin Shen
  CMST25:
    title: "Assessing the Impact of a Variant of MATZOV's Dual Attack on Kyber"
    target: https://eprint.iacr.org/2022/1750
    author:
      -
        name: Kevin Carrier
      -
        name: Charles Meyer-Hilfiger
      -
        name: Yixin Shen
      -
        name: Jean-Pierre Tillich
  Kopis26:
    title: "Kopis: A KEM for Obfuscation"
    target: https://eprint.iacr.org/2026/2268
    author:
      -
        name: Andrea Basso
      -
        name: Michael Rosenberg
  FRODOKEM:
    title: "FrodoKEM: Practical Quantum-Secure Key Encapsulation from Generic Lattices"
    target: https://frodokem.org/
    author:
      -
        org: The FrodoKEM Team
  Ogilvie26:
    title: "On the Concrete Hardness Gap Between MLWE and LWE"
    target: https://eprint.iacr.org/2026/279
    author:
      -
        name: Tabitha Ogilvie
  ADPS16:
    title: "Post-quantum key exchange - A new hope"
    target: https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/alkim
    author:
      -
        name: Erdem Alkim
      -
        name: Léo Ducas
      -
        name: Thomas Pöppelmann
      -
        name: Peter Schwabe
  Grover96:
    title: "A fast quantum mechanical algorithm for database search"
    target: https://doi.org/10.1145/237814.237866
    author:
      -
        name: Lov K. Grover
  Bernstein09:
    title: "Cost analysis of hash collisions: Will quantum computers make SHARCS obsolete?"
    target: https://cr.yp.to/papers.html#collisioncost
    author:
      -
        name: Daniel J. Bernstein
  WA-BACKUP:
    title: "Security of End-To-End Encrypted Backups"
    author:
      org: WhatsApp
    target: https://www.whatsapp.com/security/WhatsApp_Security_Encrypted_Backups_Whitepaper.pdf
  APPLE-ESCROW:
    title: "Escrow security for iCloud Keychain"
    author:
      org: Apple Inc.
    target: https://support.apple.com/guide/security/sec3e341e75d/web
  BRAVE-ACCOUNTS:
    title: "Brave Accounts: your password never leaves your device, ever."
    author:
      org: Brave
    date: 2026-08-27
    target: https://brave.com/blog/brave-accounts/
  MATTER:
    title: "Matter Specification"
    author:
      org: Connectivity Standards Alliance
    target: https://csa-iot.org/developer-resource/specifications-download-request/
  MAGIC-WORMHOLE:
    title: "Magic Wormhole"
    author:
      -
        name: Brian Warner
    target: https://magic-wormhole.readthedocs.io/


--- abstract

This document specifies OQUAKE, a post-quantum symmetric password-authenticated key
exchange (PAKE) protocol. OQUAKE lets two parties that share a password establish a
session key in two messages, with security against a quantum-capable attacker. It is
built from a key encapsulation mechanism (KEM), which this document instantiates with
ML-KEM.

This document also defines what OQUAKE shares with the protocols that build on it: a common
PAKE interface, a splittable KEM, key derivation functions, a transcript hash, message
encodings, and the security considerations that apply to all of them. Companion documents
specify OQUAKE+, the augmented version of OQUAKE for client-server settings, and CPaceOQUAKE
and CPaceOQUAKE+, which combine OQUAKE with the classical PAKE CPace.

--- middle

# Introduction

Password-Authenticated Key Exchange (PAKE) schemes are interactive
protocols that allow the participants to authenticate each other and
derive shared cryptographic keys using a (weaker) shared password.
PAKEs have a wide variety of use cases in practice, ranging from
device pairing to client-server authentication; see {{use-cases}}
for more details.

PAKEs can be symmetric or asymmetric. In a symmetric setting, both
parties share a password and use it for authentication. SPAKE2
and CPace are examples of symmetric PAKEs.
In an asymmetric, or augmented, setting (aPAKE), a client knows the password and a server only
stores a verifier for it. OPAQUE-3DH {{?OPAQUE=I-D.irtf-cfrg-opaque}} and SPAKE2+
{{?SPAKE2PLUS=RFC9383}} are examples of aPAKEs.

Existing PAKEs such as SPAKE2, CPace, SPAKE2+, and OPAQUE-3DH, provide
security in classical threat models. However, in the presence
of a quantum-capable attacker, they fail to provide the desired level of
security. For example, SPAKE2+ and OPAQUE-3DH are vulnerable to a Harvest Now, Decrypt
Later (HNDL) attack executed by a quantum-capable attacker, in which the
attacker learns the shared secret and uses it to compromise application traffic.

For a password-authenticated protocol, this HNDL threat is
more severe than for plain (unauthenticated) key exchange: breaking underlying classical
assumption of a PAKE that is not unconditionally password hiding does not merely
disclose the traffic of one harvested session, but can retroactively recover the password itself
from the harvested transcript. Since passwords are, or can be, long-lived credentials, this grants a
quantum-capable attacker indefinite impersonation capability rather than a one-time confidentiality
loss; see {{retroactive-recovery}} for a detailed treatment of this attack.
Upgrading existing protocols to provide post-quantum security is non-trivial, especially as
there are no known efficient constructions for certain building blocks used in these
protocols (such as the OPRF used in OPAQUE-3DH). As the threat of quantum-capable
attackers looms, the viability of existing aPAKE protocols in practice diminishes in time.

This document specifies OQUAKE, a post-quantum symmetric PAKE. It is the first of three
documents, which together specify four protocols:

1. This document specifies OQUAKE, along with the components, encodings, and security
   considerations that all four protocols share.
2. {{OQUAKE-PLUS}} specifies a transformation that turns a symmetric PAKE into an augmented PAKE, and
   applies it to OQUAKE to obtain OQUAKE+.
3. {{CPACEOQUAKE}} specifies hybrids with the classical PAKE CPace {{?CPACE=I-D.irtf-cfrg-cpace}}:
   CPaceOQUAKE, which runs CPace and OQUAKE sequentially, and its augmented version, CPaceOQUAKE+.

{{use-cases}} describes the deployments that motivate each protocol, {{building}} specifies how
other protocols build on OQUAKE, and {{configurations}} provides recommended configurations for
OQUAKE.

# Post-Quantum PAKE Use Cases {#use-cases}

A PAKE provides three security properties:

Confidentiality:
: The parties establish a shared session key, and thereby a confidential channel, without
  relying on a PKI.

Authentication:
: A party only successfully completes the protocol with a peer that knows the password or, in an aPAKE,
  with a server that holds a verifier for it. An active attacker can test at most one password
  guess per session.

Password hiding:
: An attacker that records a session, including any traffic protected with its session key, or even an attacker that obtains the session key directly,
  cannot later mount an offline dictionary attack on the password.

A quantum attacker can break all three properties of the classical PAKEs deployed today
({{retroactive-recovery}}). Which of these properties must be protected against quantum attacks, and which must also be hedged against a failure of a new post-quantum alternative, may be decided based on how long the password remains valuable. The following sections
describe the two resulting classes of use cases, long-lived human passwords
({{use-cases-long-lived}}) and temporary-use passwords for device pairing ({{use-cases-ephemeral}}),
and the protocol that this document recommends for each.

## Long-Lived Human Passwords {#use-cases-long-lived}

The most common aPAKE deployment authenticates a user to a server with a human-memorable
password, e.g., to log in to an account. For example, the Brave browser logs users in to their
Brave Account using OPAQUE {{BRAVE-ACCOUNTS}}. Other similar use cases include WhatsApp and Messenger end-to-end
encrypted backups {{WA-BACKUP}} and Apple's iCloud Keychain escrow service {{APPLE-ESCROW}}, which
rely on an aPAKE to protect user data. Users keep such passwords for years and often reuse them
across services. Even if they do not reuse their password, passwords are often related, so their secrecy is crucial.

All three properties matter in this setting, but password hiding matters most. Because the
password is long-lived, an attacker that recovers it from a harvested transcript can impersonate
the user in every future session until the password is changed, and on every other service where
it is reused ({{retroactive-recovery}}). Running a classical aPAKE inside a TLS connection with
post-quantum key exchange is not a substitute: deployments use an aPAKE precisely so that the
password stays hidden from any party that terminates or impersonates that TLS connection, such
as a load balancer or CDN {{BRAVE-ACCOUNTS}}, and a classical aPAKE loses this guarantee against
a quantum-capable attacker.

Moreover, the transition to post-quantum PAKEs must not weaken the password hiding property. Classical aPAKEs
hide the password from classical attackers based on well-studied assumptions, whereas a purely
post-quantum aPAKE relies on newer assumptions, newer protocols, and newer implementations. If these turn out to
be weaker than expected, every transcript recorded in the meantime becomes subject to an offline
dictionary attack. These deployments therefore call for hybrid password hiding: the password stays
hidden as long as either the classical or the post-quantum assumptions hold. CPaceOQUAKE+ {{CPACEOQUAKE}}
provides hybrid password hiding along with hybrid confidentiality and authentication,
while the server only stores a verifier.

Some deployments with long-lived passwords require both parties to know the password. This is
the case, for example, in Wi-Fi networks that use the Simultaneous Authentication of Equals (SAE)
handshake of IEEE 802.11. Such deployments can use CPaceOQUAKE, which provides the same hybrid
protection but, like any symmetric PAKE, does not protect the password if a party's stored state
is compromised.

OQUAKE+ {{OQUAKE-PLUS}} may serve client-server deployments whose policy requires the exclusive use of post-quantum
algorithms. It needs one round trip fewer than CPaceOQUAKE+, but does not provide hybrid password
hiding.

## Temporary-Use Passwords and Device Pairing {#use-cases-ephemeral}

A common use case is for two devices to set up a secure channel based on a short code or PIN, e.g., displayed on one
device and entered into the other. Such a code is typically valid for only a few minutes, so
password hiding matters little: an attacker that recovers the code after it has expired gains
nothing. For example, Magic Wormhole {{MAGIC-WORMHOLE}} transfers files between two computers
using SPAKE2 with a code that can be used only once. As another example, Matter {{MATTER}} commissions smart-home devices on IP networks using
SPAKE2+ with a short setup code that can only be used during a short commissioning window, and then uses the resulting channel to provision the device with
the credentials of the home network and an operational certificate.

Confidentiality and authentication certainly need post-quantum protection today. The pairing
channel is typically used to provision long-term secrets, such as network credentials, so
harvesting a pairing session exposes those secrets even though the code itself has expired.
Moreover, many device pairing deployments involve lightweight devices that often remain in use for many years with few or no software updates. A
device that ships with a classical PAKE will still be paired, e.g., after a reset or a change of
owner, once quantum-capable attackers exist. Against SPAKE2 or SPAKE2+, such an attacker only
needs to compute a single discrete logarithm in advance to recover the code from one protocol
run, well within its lifetime, and use it to pair with the device ({{retroactive-recovery}}). The
quantum annoyance of CPace {{ES21}} only raises this cost to one discrete logarithm per guess, and a short PIN does not require many guesses.
Since the PAKE in such a device cannot be replaced later, it needs to be post-quantum from the
start.

These deployments thus need a PAKE with post-quantum confidentiality and authentication, but not
necessarily password hiding. Use cases that involve low crypto agility (such as for lightweight smart-home devices) call for PAKEs that hedge against a failure of their new post-quantum components, which
makes CPaceOQUAKE the natural choice. Deployments in which the device stores only a verifier for
its code, such as Matter, can use CPaceOQUAKE+ instead.
If updating the PAKE at a later time is not considered challenging and no long-lived secrets are sent over the
channel, one can use OQUAKE or OQUAKE+ instead.

Finally, some deployments must complete the PAKE in a single round trip. For example, the PAKE extension
for TLS 1.3 {{?TLS-PAKE=I-D.ietf-tls-pake}} carries one PAKE message in the ClientHello and one
in the ServerHello. CPaceOQUAKE requires three messages and does not fit this flow, whereas
OQUAKE requires two. OQUAKE may therefore be a suitable post-quantum alternative where no more roundtrips can be permitted.

# Conventions and Definitions {#conventions}

{::boilerplate bcp14-tagged}

## Notation and Terminology

The following functions and operators are used throughout the document.

- The function `random(n)` generates a cryptographically secure pseudorandom
  byte string of length `n` bytes.
- The associative binary operator `||` denotes concatenation of two byte strings.
- The binary function `XOR(a, b)` denotes an element-wise XOR operation between
  two byte strings `a` and `b` of the same length.
- The function `lv_encode` encodes a byte string with a two-byte, big-endian
  length prefix. For example, lv_encode((0x00, 0x01, 0x02)) = (0x00, 0x03, 0x00, 0x01, 0x02).
  It fails if the byte string is longer than 65535 bytes.
  The function `lv_decode` parses a byte string that is expected to be encoded
  with a two-byte length preceding the remaining bytes, e.g.,
  `lv_decode((0x00, 0x03, 0x00, 0x01, 0x02)) = (0x00, 0x01, 0x02)`. Note that `lv_decode`
  can fail when the length of the actual bytes does not match that encoded in the
  prefix. For example, `lv_decode((0xFF, 0xFF, 0x00))` will fail.
- The notation `bytes[l : h]` refers to the slice of byte array `bytes` starting
  at index `l` and ending at index `h-1`. For example, given `bytes = (0x00, 0x01, 0x02)`, then `bytes[0 : 1] = 0x00` and `bytes[0 : 3] = (0x00, 0x01, 0x02)`. Similarly, the notation `bytes[l :]` refers to the slice of the byte
  array `bytes` starting at `l` until the end of `bytes`, i.e., `bytes[l :] = bytes[l : len(bytes)]`.
- The value `None` denotes an optional input that is not provided. Wherever such an
  input is used as a byte string, e.g., in a concatenation, it is equivalent to the
  empty string `b""`. In particular, `lv_encode(None) = lv_encode(b"") = (0x00, 0x00)`.

All algorithms and procedures described in this document are laid out
in a Python-like pseudocode. Each function takes a set of inputs and parameters
and produces a set of output values. Parameters become constant values once
the protocol variant and the configuration are fixed.

# Cryptographic Dependencies {#crypto-deps}

OQUAKE has two primary dependencies:

- Splittable Binary Key Encapsulation Mechanism with specific uniformity properties (binary UPK-ANO-KEM, or BUA-sKEM); {{deps-BUA-sKEM}}
- Key Derivation Function (KDF); {{deps-symmetric}}

{{configurations}} specifies different combinations of these dependencies
that are suitable for implementation. A BUA-sKEM is a KEM ({{deps-kem}}) with additional properties.

## Key Encapsulation Mechanism {#deps-kem}

A Key Encapsulation Mechanism (KEM) is an algorithm that is used for exchanging
a secret from one party to another. We require an IND-CCA-secure KEM. It consists of the following syntax.

- KeyGen(): Randomized algorithm to generate a key pair `(sk, pk)`.
- Encaps(pk): Randomized algorithm to generate an ephemeral,
  fixed-length symmetric key (the KEM shared secret) and
  a fixed-length encapsulation of that key that can be decapsulated
  by the holder of the secret key corresponding to `pk`. This function
  can raise an `EncapsError` on encapsulation failure.
- Decaps(ct, sk): Deterministic algorithm using the secret key `sk`
  to recover the ephemeral symmetric key (the KEM shared secret) from
  its encapsulated representation `ct`. This function can raise a
  `DecapsError` on decapsulation failure.
- Nct: The length in bytes of an encapsulated key produced by this KEM.
- Npk: The length in bytes of a public key for this KEM.

## Splittable binary KEM {#deps-BUA-sKEM}

A KEM is binary if every byte string of length Npk is a valid public key, i.e.,
Encaps accepts any such string.

A binary KEM with uniform public keys and anonymous ciphertexts, denoted
a binary UPK-ANO-KEM, supports the same functions as defined above for
a KEM. Besides being IND-CCA
secure, it must also achieve two additional security properties.
A binary UPK-ANO-KEM is IND-CCA secure and it requires that:

1. Public keys are indistinguishable from random strings of bytes (of
the same length), i.e. uniform public keys (UPK); and

2. Ciphertexts are anonymous in the presence of chosen ciphertext
attack (ANO-CCA), i.e. anonymous ciphertexts (ANO).

These additional properties are crucial for the security of OQUAKE. In
other words, one MUST NOT use a KEM that has no uniform public keys
and/or no anonymous ciphertexts in place of a UPK-ANO-KEM.

In this specification, we also require a third property: the KEM must be splittable. A splittable KEM (sKEM) implements the `Split(pk) -> (ut, rho)` function and its inverse, which takes a public key and splits it into a part `rho` that is independent of the KEM's secret key and can therefore be made public, and a part `ut` that does depend on the secret key. This property allows parties to perform variable-time operations on `rho` without revealing information about the secret key. We use Nrho to denote the byte-length of rho and Nt to denote the byte-length of ut. We use `Combine(ut, rho) -> pk` to refer to the inverse operation of `Split`. A BUA-sKEM whose public keys can be processed entirely in constant time can use a zero-length `rho`, i.e., Nrho = 0, in which case `ut` is the entire public key ({{ML-BUA-sKEM}}).

In the remainder of this specification, we abbreviate 'splittable binary UPK-ANO-KEM' as BUA-sKEM.
A BUA-sKEM is constructed from a base KEM together with a public-key encoding: a configuration-specific
pair of functions `Encode` and `Decode` that map the base KEM's encapsulation keys to and from uniform
public keys ({{ML-BUA-sKEM}}). Making the encoding a configuration choice -- like the choice of KDF or
KSF -- rather than a fixed part of the construction lets the same BUA-sKEM construction be instantiated
with different base KEMs, each supplying the encoding appropriate to its public keys.
This specification uses variants of ML-KEM-768 and ML-KEM-1024 {{FIPS203}}, which we denote by
ML-BUA-sKEM-768 and ML-BUA-sKEM-1024. Because ML-KEM's encapsulation keys are not uniform, these
instances use the Kemeleon encoding of ML-KEM encapsulation keys {{!KEMELEON=I-D.irtf-cfrg-kemeleon}}
as their public-key encoding ({{ML-BUA-sKEM}}). Note that, while Kemeleon provides uniform encoding for
KEM ciphertexts and public keys, we only require uniform encoding for public keys. A base KEM whose
public keys are already uniform byte strings, such as FrodoKEM {{FRODOKEM}} or Kopis {{Kopis26}}, can
instead instantiate the public-key encoding with the identity function, with no security regression
({{params-oquake}}). Future specifications can replace ML-BUA-sKEM with another splittable binary
UPK-ANO-KEM that is more efficient if one becomes available.

### ML-BUA-sKEM {#ML-BUA-sKEM}

A BUA-sKEM is built from a base KEM and a public-key encoding, a pair of functions
`Encode` and `Decode` that re-encode the base KEM's public keys as uniform public keys
and back without changing the internals of the base KEM. `Encode(ek)` maps a base-KEM
encapsulation key `ek` to a uniform public key `upk`, and `Decode(upk)` is its inverse.
The encoding is specified by the configuration, just like the KDF and KSF, and it MUST
satisfy the following:

- `Decode(Encode(ek)) == ek` for every base-KEM encapsulation key `ek`;
- every byte string of the public-key length is a valid input to `Decode`, so that the
  BUA-sKEM is binary ({{deps-BUA-sKEM}});
- the statistical distance between an encoded public key and a uniform byte string is at
  most 2^-128, as required in {{params-oquake}}; and
- `Encode` and `Decode` run in constant time with respect to the encapsulation key, its
  encoding, and any encoding randomness, and `Encode` can encode every encapsulation key
  and cannot fail, because in the PAKEs described in this specification the encoding is
  applied to secret-dependent keys ({{timing-and-tempo}}). If `Encode` is randomized, its
  randomness MUST be kept secret.

Encodings that use rejection sampling, such as Kemeleon's `EncodeEkR`, cannot encode every
encapsulation key, so they do not meet the first and last requirements above, and using one
would require additional security analysis.

A base KEM whose public keys are already uniform byte strings -- for example FrodoKEM
{{FRODOKEM}}, whose power-of-two modulus makes its packed public keys uniform, or Kopis
{{Kopis26}} -- satisfies these requirements with the identity function as both `Encode`
and `Decode`. Such a KEM needs no separate encoding step and incurs no security regression:
the encoded public keys are exactly the base KEM's public keys, so the statistical distance
term in {{params-oquake}} is zero.

Such a base KEM must still provide `Split` and `Combine` ({{deps-BUA-sKEM}}). For FrodoKEM
and Kopis, `Split` returns the entire public key as `ut` and a zero-length `rho`, and
`Combine(ut, rho)` returns `ut`, so that Nrho = 0 and Nt = Npk. OQUAKE then masks the
whole public key, including the public seed from which the base KEM derives its matrix,
as in NoIC {{ABJ25}}. This is possible because these KEMs expand that seed in constant
time, without rejection sampling, so no timing leak about the seed has to be avoided
({{timing-and-tempo}}). It also keeps the seed out of the attacker's control: in an
active attack, the seed of the public key that the responder encapsulates to is masked
together with the rest of the key, so the attacker cannot choose it without knowing the
password ({{params-oquake}}). A base KEM that splits off its seed in the clear, as ML-BUA-sKEM
does, relies instead on the analysis in {{TEMPO}}.

Because ML-KEM's encapsulation keys are not uniform, ML-BUA-sKEM instantiates the public-key
encoding with Kemeleon {{KEMELEON}}: `Encode` is `Kemeleon.EncodeEk` and `Decode` is
`Kemeleon.DecodeEk`, and both MUST run in constant time as required above.
`Kemeleon.EncodeEk` can encode every encapsulation key and cannot fail. It is randomized,
and its randomness MUST be
kept secret {{KEMELEON}}. ML-BUA-sKEM sets Kemeleon's statistical distance parameter
Kemeleon.t to 132, which bounds the statistical distance between an encoded public key
and a uniform byte string as required in {{params-oquake}}.
Because `Kemeleon.EncodeEk` leaves the final 32 bytes (rho) of the encoding untouched,
the resulting uniform public key remains splittable in the same way as the
underlying ML-KEM public key.

This document uses the following parameter sets.

| Parameter set    | ML-KEM      | Kemeleon.t |  Npk |  Nt  | Nrho |  Nct |
|------------------|-------------|------------|------|------|------|------|
| ML-BUA-sKEM-768  | ML-KEM-768  |     132    | 1205 | 1173 |  32  | 1088 |
| ML-BUA-sKEM-1024 | ML-KEM-1024 |     132    | 1596 | 1564 |  32  | 1568 |
{: #tab-ml-bua-skem title="ML-BUA-sKEM parameter sets"}

ML-BUA-sKEM is defined as follows.
ML-KEM.KeyGen is specified in {{FIPS203}}, which generates encapsulation key ek and decapsulation key dk.

~~~
ML-BUA-sKEM.KeyGen

Output:
- sk, a secret decapsulation key, a byte string
- upk, a uniform public key for encapsulation, a byte string of ML-BUA-sKEM.Npk bytes

Parameters:
- ML-KEM, the ML-KEM parameter set
- Encode, the public-key encoding, instantiated with Kemeleon.EncodeEk using statistical distance parameter Kemeleon.t

def KeyGen():
  (ek, dk) = ML-KEM.KeyGen()
  upk = Encode(ek)
  return dk, upk
~~~

With Kemeleon.t = 132, Kemeleon encodes each polynomial of an ML-KEM encapsulation key in 391 bytes instead of 384, so the uniform public keys produced by ML-BUA-sKEM are longer than those produced by ML-KEM.
ML-BUA-sKEM encodes each integer output by Kemeleon's VectorEncode as a little-endian byte string of 391 bytes, and Kemeleon.DecodeEk decodes it in the same way.
The final 32 bytes of the public key still represent the part that does not depend on the secret key.
For this reason, Nrho = 32 and Nt = ML-BUA-sKEM.Npk - 32.

For ML-BUA-sKEM, the split operation is defined as follows.

~~~
ML-BUA-sKEM.Split

Input:
- upk, an ML-BUA-sKEM public key, a byte string of ML-BUA-sKEM.Npk bytes

Output:
- ut, part of the uniform public key that depends on the secret key
- rho, part of the uniform public key that does NOT depend on the secret key

def Split(upk):
  ut = upk[0 : ML-BUA-sKEM.Nt]
  rho = upk[ML-BUA-sKEM.Nt : ML-BUA-sKEM.Npk]
  return ut, rho
~~~

For ML-BUA-sKEM, the inverse of the split operation is concatenation.

~~~
ML-BUA-sKEM.Combine

Input:
- ut, part of the uniform public key that depends on the secret key
- rho, part of the uniform public key that does NOT depend on the secret key

Output:
- upk, an ML-BUA-sKEM public key, a byte string of ML-BUA-sKEM.Npk bytes

def Combine(ut, rho):
  return ut || rho
~~~

ML-BUA-sKEM encapsulation undoes the uniform encoding performed during key generation before calling ML-KEM.Encaps on the non-uniform public key.

~~~
ML-BUA-sKEM.Encaps

Input:
- upk, an ML-BUA-sKEM public key

Output:
- k, a symmetric shared secret, a byte string
- ct, an anonymous ciphertext encapsulating k, a byte string

Parameters:
- ML-KEM, the ML-KEM parameter set
- Decode, the public-key encoding's inverse, instantiated with Kemeleon.DecodeEk

def Encaps(upk):
  pk = Decode(upk)
  return ML-KEM.Encaps(pk)
~~~

The decapsulation procedure for ML-BUA-sKEM is exactly the same as for ML-KEM.

~~~
ML-BUA-sKEM.Decaps

Input:
- ct, an anonymous ciphertext encapsulating k, a byte string
- sk, a secret decapsulation key, a byte string

Output:
- k, a symmetric shared secret, a byte string

def Decaps(ct, sk):
  return ML-KEM.Decaps(ct, sk)
~~~

## Key Derivation Function {#deps-symmetric}

A Key Derivation Function (KDF) is a function that takes some source of initial
keying material and uses it to derive one or more cryptographically strong keys.
This specification uses a KDF with the following API and parameters:

- Extract(salt, ikm): Extract a pseudorandom key of fixed length `Nx` bytes from
  input keying material `ikm` and an optional byte string `salt`.
- Expand(prk, info, L): Expand a pseudorandom key `prk` using the optional string `info`
  into `L` bytes of output keying material.
- Nx: The output size of the `Extract()` function in bytes.

Where an input to a KDF or KSF concatenates several fields, each variable-length field is encoded with `lv_encode`, so that distinct field values always yield distinct inputs.
Variable-length values are never used as the salt of `Extract`, since HMAC, which HKDF uses, maps some distinct keys to the same key, e.g., keys that differ only in trailing zero bytes.

The security analysis of the protocols in this document models the KDF as a random
oracle. The KDF MUST therefore be one that is reasonably modeled as a random oracle,
such as HKDF {{!RFC5869}} instantiated with SHA-256.

This document defines two KDFs. HKDF-SHA-256 is HKDF instantiated with SHA-256, for which
Nx = 32. KDF-TurboSHAKE256 is built on TurboSHAKE256 {{!TURBOSHAKE=RFC9861}}, using two
domain separation bytes to distinguish Extract from Expand, and Nx = 32:

- `Extract(salt, ikm) = TurboSHAKE256(M = lv_encode(salt) || ikm, D = 0x01, Nx)`
- `Expand(prk, info, L) = TurboSHAKE256(M = lv_encode(prk) || info, D = 0x02, L)`

KDF-TurboSHAKE256 lets implementations that already carry SHA-3 and SHAKE for ML-KEM avoid
SHA-2, HMAC, and HKDF; see {{config-oquake-mlbuaskem1024-turboshake256}} for a configuration that uses it.

[[OPEN ISSUE: KDF-TurboSHAKE256 is proposed so that future configurations with Kopis or
FrodoKEM can match other specifications of the same constructions byte for byte, and to
offer a SHA-3-based KDF. It may be replaced by another SHA-3-based instantiation, e.g.,
SHA3-512 for Extract and SHAKE256 for Expand, or dropped.]]

# Overview {#overview}

OQUAKE and the protocols that build on it ({{OQUAKE-PLUS}} {{CPACEOQUAKE}}) share a common interface.
Applications provide a
password-related string PRS (or, in the augmented PAKEs, a password verifier derived
from it), optional client and server identifiers U and S (e.g., a device identifier, an
IP address, a URL, or an account name), and optional associated data aad. Two
parties obtain matching session keys only if their PRS, U, S, and aad match. See
{{identities}} for more discussion about the identifiers and how they are chosen in
practice.

U and S are bound from the first message on, so both parties need to know them before
the protocol starts. The protocols encode them as the public_context, the output of
the `EncodePublicContext` utility function, which the functions below take as input.
The aad, in contrast, is only bound into the final session key and key confirmation
values, so a party needs it only when it derives its session key, i.e., after the first
round trip. This allows parties to bind information that becomes available while the
protocol runs, e.g., identifiers or parameters that they exchange alongside the first
protocol messages. The aad is never sent on the wire by these protocols;
the application conveys it, if needed, and both parties MUST input the same value. Data
in aad is only implicitly authenticated, so a party MUST NOT act on it before it has
confirmed the session key. The augmented PAKEs confirm the session key during password
confirmation; OQUAKE and CPaceOQUAKE do not, so an application that uses them has to
confirm the key itself, e.g., by successfully processing a message protected with it.
See {{associated-data}} for further discussion.

None of the protocols takes a session identifier. OQUAKE also takes a secret_context,
which is not an input of the application-facing interface: it is used only by
protocols that run OQUAKE after another PAKE, to feed the session key of that PAKE into OQUAKE
({{building}}). A standalone
use of OQUAKE passes None, and implementations SHOULD NOT expose secret_context to
applications.

The byte-level encoding produced by `EncodePublicContext`, along with the encodings of
the protocol messages, is specified in {{encodings}}; the main body of this document
describes protocol messages abstractly as tuples of named fields.

## Transcript Hash {#transcript-hash}

Along with its session key, each PAKE outputs a transcript hash th, computed with the TH function below.
The th publicly binds to the public_context and to all protocol messages of
the session. It does not include aad, but depends on it through the key confirmation
values that it covers.
Applications can use th to bind a higher-level protocol to a PAKE session.

~~~
TH

Input:
- label, a byte string identifying the protocol
- f_1, ..., f_n, the fields to hash, byte strings

Output:
- th, a transcript hash of KDF.Nx bytes

Parameters:
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def TH(label, f_1, ..., f_n):
  return KDF.Extract(DST || "TH-" || label,
                     lv_encode(f_1) || ... || lv_encode(f_n))
~~~

## Building on OQUAKE {#building}

Other protocols can use OQUAKE as a component. This section specifies what OQUAKE provides to
such an outer protocol, and what it requires from it. OQUAKE+ {{OQUAKE-PLUS}} and CPaceOQUAKE
{{CPACEOQUAKE}} are both outer protocols of OQUAKE, and CPaceOQUAKE+ {{CPACEOQUAKE}} is in turn an
outer protocol of CPaceOQUAKE.

Transcript hash:
: The transcript hash th is an output of OQUAKE, just like the session key. When an outer protocol
  sequentially composes two sub-protocols, the later one binds the th of the preceding one. An
  implementation of OQUAKE MUST therefore make th available to an outer protocol. An
  implementation that only supports standalone use does not need to expose th to its callers.

Domain separation tag:
: The domain separation tag DST is a parameter that the outermost protocol supplies. In a standalone
  use of OQUAKE, it is the DST of the OQUAKE configuration ({{configurations}}). When OQUAKE runs
  within an outer protocol, the DST of the outermost configuration applies throughout, including
  within OQUAKE, in place of the DST of the OQUAKE configuration.

Preceding stage:
: An outer protocol that runs another PAKE before OQUAKE passes the session key of that PAKE as
  secret_context, and binds its transcript hash by calling `EncodePublicContext` with that hash as
  prev_th ({{public-context-encoding}}).

# The OQUAKE Protocol {#oquake}

OQUAKE is a post-quantum symmetric PAKE built on a BUA-sKEM and KDF, using 2
rounds of a Feistel network to password-encrypt the BUA-sKEM public key. The
OQUAKE protocol is based on the Tempo protocol analyzed in {{TEMPO}}. If the
BUA-sKEM provides security against quantum-enabled attacks, then so does OQUAKE.
{{quantum-attackers}} discusses to what extent this has been proven.
OQUAKE implements the common interface described in {{overview}}: it consists of two
messages sent between initiator and responder, produced by
the functions Init, Respond, and Finish, described below. Both parties take as input a password-related
string PRS, a public_context, a secret_context, and aad, which the responder needs when it calls Respond
and the initiator needs only when it calls Finish. Upon completion, both parties obtain matching session keys if
their PRS, public_context, secret_context, aad, and key length (specified by Nkey) match. Otherwise,
they obtain random session keys. Either party can act as the initiator: in OQUAKE+
{{OQUAKE-PLUS}} the client initiates, whereas in CPaceOQUAKE {{CPACEOQUAKE}} the
server does.

When a secret_context is provided, OQUAKE derives an effective password from (PRS, secret_context) and uses it in place
of PRS throughout the protocol. This allows OQUAKE to be securely composed with a preceding protocol
stage whose output key is provided as the secret_context ({{building}}).

OQUAKE does not take a session identifier. The public_context encodes the optional client and server
identifiers U and S, which both parties need to know before the protocol starts.

[[OPEN ISSUE: Earlier versions of this document required a unique session identifier, as required by the
UC analysis of NoIC {{ABJ25}}. A proof that Tempo realizes the bare PAKE functionality, which needs
no session identifier ({{identities}}), has been reported by its authors but is not yet published.
Confirm that this result covers OQUAKE as specified, including the aad that is bound into the key and the
tag h, and cite it once it is published.]]

The specification follows the design as presented in {{VJWYMS25}}, adjusted to use the Tempo protocol {{TEMPO}}
and a splittable KEM rather than the NoIC protocol {{ABJ25}}. This prevents timing attacks caused by rejection
sampling in ML-KEM. See {{timing-and-tempo}} for more information on the timing attack and this fix.

The byte-level encoding of the OQUAKE protocol messages is specified in {{encodings}}.

## Initiation

Init takes as input the initiator's PRS, a public_context, and a secret_context.
It does not take aad, which the initiator only needs in Finish.
It produces a state for the initiator to store, as well as a
protocol message that is sent to the responder. Its implementation is as follows.
In the comments, H denotes the random oracle of the protocol's security analysis,
which this document instantiates with the KDF ({{deps-symmetric}}).

~~~
OQUAKE.Init

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string
- secret_context, optional secret context, a byte string

Output:
- state, opaque state for the initiator to store
- msg, a protocol message for the initiator to send to the responder

Parameters:
- BUA-sKEM, a BUA-sKEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Init(PRS, public_context, secret_context):
  prk_ePRS = KDF.Extract(DST || "OQUAKE-context", lv_encode(PRS) ||
                         lv_encode(public_context) ||
                         lv_encode(secret_context))
  effective_PRS = KDF.Expand(prk_ePRS, DST || "effective_PRS", Nkey)

  (sk, pk) = BUA-sKEM.KeyGen()
  (ut, rho) = BUA-sKEM.Split(pk)

  r = random(Nr)

  // T = XOR(ut, H(effective_PRS, rho, r))
  prk_T_pad = KDF.Extract(effective_PRS, DST || "OQUAKE" || rho || r)
  T_pad = KDF.Expand(prk_T_pad, DST || "T_pad", BUA-sKEM.Nt)
  T = XOR(ut, T_pad)

  // s = XOR(r, H(effective_PRS, rho, T))
  prk_s_pad = KDF.Extract(effective_PRS, DST || "OQUAKE" || rho || T)
  s_pad = KDF.Expand(prk_s_pad, DST || "s_pad", Nr)
  s = XOR(r, s_pad)

  msg = (s, T, rho)

  return State(effective_PRS, sk, pk, rho, s, T, public_context), msg
~~~

## Response

Respond takes as input the PRS, a public_context, a secret_context, aad, and the initiator's protocol message.
It produces a protocol message intended to be sent to the initiator, an Nkey-byte symmetric key, and a transcript hash.
Its implementation is as follows.

~~~
OQUAKE.Respond

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string
- secret_context, optional secret context, a byte string
- aad, optional associated data, a byte string
- init_msg, the initiator's protocol message

Output:
- resp_msg, a protocol message for the responder to send to the initiator
- key, output shared secret, a byte string of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- BUA-sKEM, a BUA-sKEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Respond(PRS, public_context, secret_context, aad, init_msg):
  (s, T, rho) = init_msg

  prk_ePRS = KDF.Extract(DST || "OQUAKE-context", lv_encode(PRS) ||
                         lv_encode(public_context) ||
                         lv_encode(secret_context))
  effective_PRS = KDF.Expand(prk_ePRS, DST || "effective_PRS", Nkey)

  prk_s_pad = KDF.Extract(effective_PRS, DST || "OQUAKE" || rho || T)
  s_pad = KDF.Expand(prk_s_pad, DST || "s_pad", Nr)
  r = XOR(s, s_pad)

  prk_T_pad = KDF.Extract(effective_PRS, DST || "OQUAKE" || rho || r)
  T_pad = KDF.Expand(prk_T_pad, DST || "T_pad", BUA-sKEM.Nt)
  ut = XOR(T, T_pad)

  pk = BUA-sKEM.Combine(ut, rho)
  (k, ct) = BUA-sKEM.Encaps(pk)

  prk_sk = KDF.Extract(effective_PRS, DST || "OQUAKE" ||
                       s || T || rho || pk || ct || k || lv_encode(aad))
  h = KDF.Expand(prk_sk, DST || "confirm", Nkc)
  key = KDF.Expand(prk_sk, DST || "key", Nkey)

  resp_msg = (ct, h)
  th = TH("OQUAKE", public_context, s, T, rho, ct, h)

  return resp_msg, key, th
~~~

## Finish {#quake-finish}

Finish takes as input the initiator-created state that is output from Init,
the responder's reply message resp\_msg, and aad. It produces a symmetric key
and a transcript hash that are output to the initiator.

Finish does not raise an error when key confirmation or decapsulation fails.
Instead, it returns a freshly sampled random key, so that a party that does not
hold the correct PRS obtains an unrelated session key rather than a
distinguishable failure signal. Callers therefore MUST NOT treat the output of
Finish as evidence that the peer knows the password; in the augmented PAKEs, that
evidence comes from password confirmation {{OQUAKE-PLUS}}.

Its implementation is as follows.

~~~
OQUAKE.Finish

Input:
- state, opaque state for the initiator to store
- resp_msg, the responder's protocol message
- aad, optional associated data, a byte string

Output:
- key, output shared secret, a byte string of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- BUA-sKEM, a BUA-sKEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Finish(state, resp_msg, aad):
  (effective_PRS, sk, pk, rho, s, T, public_context) = state
  (ct, h) = resp_msg

  th = TH("OQUAKE", public_context, s, T, rho, ct, h)

  try:
    k = BUA-sKEM.Decaps(ct, sk)
  catch DecapsError:
    return random(Nkey), th

  prk_sk = KDF.Extract(effective_PRS, DST || "OQUAKE" ||
                       s || T || rho || pk || ct || k || lv_encode(aad))
  h_expected = KDF.Expand(prk_sk, DST || "confirm", Nkc)
  if h != h_expected:
    return random(Nkey), th

  key = KDF.Expand(prk_sk, DST || "key", Nkey)
  return key, th
~~~

# Configurations {#configurations}

OQUAKE is instantiated by selecting its cryptographic components, a BUA-sKEM and a KDF.
This section gives RECOMMENDED configurations for OQUAKE, in order of preference, and the rules
that also apply to the configurations of protocols that build on it.
{{test-vectors}} contains test vectors for the first configuration, and for the configuration with
KDF-TurboSHAKE256.
The preferred configuration uses ML-KEM-1024, which provides a larger security margin ({{params-oquake}}).
The configuration with ML-KEM-768 can be considered when the bandwidth cost would otherwise be too high.

## Identifiers and Domain Separation Tags {#identifiers}

Each configuration has an identifier containing the protocol name and the names of its components, each in lowercase and without punctuation.
For OQUAKE, the only component that is always named is the BUA-sKEM.
The identifier ends with the KDF if it is not HKDF-SHA-256, e.g., `turboshake256` for KDF-TurboSHAKE256.
Since the identifier determines the DST, which enters every KDF input, this binds the configuration's components and parameters, without sending them.

Each DST below is the SHA3-256 hash {{FIPS202}} of the configuration's identifier,
i.e., DST = SHA3-256(identifier), where the identifier is encoded in ASCII.
The DST is the 32-byte hash value, given in hexadecimal.
When one protocol builds on another, the DST of the outermost configuration applies
throughout, including within the inner protocols ({{building}}). The DST
values of nested configurations are therefore alternatives, not values to be combined.

## Common Parameters {#config-params}

The RECOMMENDED parameters, common to all configurations below, are (see
{{params}}):

- Nkc = 32
- Nr = 64
- Nkey = 32

## OQUAKE with ML-KEM-1024 {#config-oquake-mlbuaskem1024}

This is the preferred configuration ({{params-oquake}}).

- Identifier: `oquake-mlbuaskem1024`
- BUA-sKEM: ML-BUA-sKEM-1024 ({{tab-ml-bua-skem}})
- KDF: HKDF-SHA-256
- DST: 3517debdf9fd6dac46bba0ed2c44cd88ed54aa24f66da1d3dbd044108382279c

## OQUAKE with ML-KEM-768 {#config-oquake-mlbuaskem768}

This configuration can be considered when the bandwidth cost would otherwise be too high.

- Identifier: `oquake-mlbuaskem768`
- BUA-sKEM: ML-BUA-sKEM-768 ({{tab-ml-bua-skem}})
- KDF: HKDF-SHA-256
- DST: 03f8527c5faad4e3f01a42077ab96e8bfdeb0bda8938e7cd3cf8819a0e5b4a30

## OQUAKE with ML-KEM-1024 and KDF-TurboSHAKE256 {#config-oquake-mlbuaskem1024-turboshake256}

This configuration is the preferred configuration with
KDF-TurboSHAKE256 ({{deps-symmetric}}) in place of HKDF-SHA-256.
It suits implementations that prefer to use only SHA-3-based primitives.

- Identifier: `oquake-mlbuaskem1024-turboshake256`
- BUA-sKEM: ML-BUA-sKEM-1024 ({{tab-ml-bua-skem}})
- KDF: KDF-TurboSHAKE256
- DST: 74614682d4b1187eb715ed549a72595916c3f83fc5c7a1468a40110233f0ec9d

## Defining New Configurations {#new-configurations}

Other documents can define configurations as needed for their use case, subject to the following requirements.
Documents that specify protocols that build on OQUAKE can add requirements for the components that they introduce.

1. A configuration MUST specify every component used by the protocol it configures.
2. A configuration's identifier MUST be distinct from the identifier of any other
   configuration, and its DST MUST be the SHA3-256 hash of its identifier, as for the
   configurations in this document. A configuration that differs from another in any
   component or parameter MUST have a different
   identifier. Since no registry enforces this, a configuration
   defined in another document SHOULD use an identifier that starts with a name unique
   to that document.
3. A configuration MUST meet the following minimums, which follow from the analysis in {{params}}:
   - The BUA-sKEM achieves b >= 128 against both classical and quantum
     attackers ({{params-oquake}}), which excludes ML-KEM-512.
   - Nr >= 64, Nkc >= 32, Nkey >= 32, and the KDF's Nx >= 32.
   - The BUA-sKEM's public-key encoding ({{deps-BUA-sKEM}}) has a statistical distance
     from uniform of at most 2^-128 per public key ({{params-oquake}}). For ML-BUA-sKEM
     this requires Kemeleon.t >= 132; a base KEM whose public keys are already uniform MAY
     use the identity encoding, for which this distance is zero.

# Implementation Considerations {#impl}

Some functions included in this specification are fallible (as noted by their ability
to raise exceptions). The explicit errors generated
throughout this specification, along with conditions that lead to each error,
are as follows:

- EncapsError: KEM encapsulation failed; {{deps-kem}}
- DecapsError: KEM decapsulation failed; {{deps-kem}}

Note that a decapsulation failure inside OQUAKE.Finish ({{quake-finish}}) is not
surfaced as a DecapsError. As described in {{quake-finish}}, OQUAKE.Finish returns
a random key in that case so that a failure is indistinguishable from a mismatched
password. Implementations SHOULD NOT convert this into a distinguishable error, as
doing so would leak whether the peer holds the correct PRS.

The KEMs in the configurations of this document and its companions use implicit rejection: decapsulating a
ciphertext of the correct length does not fail, but yields an unrelated key. A DecapsError
therefore only results from malformed input.

Similarly, ML-BUA-sKEM.Encaps does not fail, because Kemeleon.DecodeEk outputs a valid ML-KEM
encapsulation key for every input of Npk bytes.

Beyond these explicit errors, implementations can produce implicit errors.
For example, if protocol messages sent between client and server do not match
their expected size, an implementation should produce an error.

The errors in this document are meant as a guide for implementors. They are not an
exhaustive list of all the errors an implementation might emit. For example, an
implementation might run out of memory.

# Security Considerations {#security}

This section discusses security considerations for OQUAKE, and those that OQUAKE shares with the
protocols that build on it.

## Security Against Quantum Attackers {#quantum-attackers}

The security proofs of OQUAKE and of the protocols that build on it are in the universal composability (UC) framework under the classical random oracle model.
{{BJ26}} shows that OQUAKE-style protocols do not realize the standard UC PAKE functionality against attackers with quantum access to the random oracle, because a simulator cannot extract the password.
Note that this does not lead to an attack that recovers passwords or keys, and {{BJ26}} does prove stand-alone game-based security in the quantum random oracle model for a closely related protocol.

## Retroactive Password and Session Key Recovery {#retroactive-recovery}

A PAKE is unconditionally password hiding if its protocol messages remain statistically
independent of the password even when every computational assumption underlying the PAKE fails.
Few efficient PAKEs achieve this: CPace does, but
OQUAKE does not, and this is true of PAKEs generally, not just the ones specified in this document.
Even for a PAKE with this property, it does not by itself
mean that a session key stays safe once it *is* checked against something -- e.g.,
confirmed directly, or used to encrypt subsequent traffic, as happens in an ordinary standalone
deployment. This section generalizes that observation into a broader principle and uses it
to answer two concrete questions: which classical PAKEs allow a quantum-capable attacker to
retroactively recover a session when deployed this ordinary way, and does the same hold for
EKE-style PAKEs.

The general principle is this: for any PAKE that is not unconditionally password hiding, breaking
its underlying computational assumption -- whether that happens contemporaneously or, as with a
future quantum computer, retroactively against a transcript recorded today -- allows an attacker
to mount an offline dictionary attack against that transcript, provided the attacker also has some
way to check a candidate password against it. In practice that check comes for free: an explicit
password-confirmation message, present in most aPAKEs, serves directly as the check, and even
without one, any subsequent application traffic encrypted under the resulting session key serves
the same purpose. Once the attacker recovers the password this way, two consequences follow. First,
the attacker can derive the session key of the harvested session and decrypt its traffic, exactly
as in ordinary Harvest Now, Decrypt Later against unauthenticated key exchange. Second, and unlike
that ordinary case, the attacker also now holds a long-lived credential: they can impersonate the
client in every future session until the password is changed. Retroactive password recovery is
therefore strictly worse for a PAKE than HNDL is for plain key exchange, which is why deploying a
post-quantum KEM only at the transport layer, as discussed in {{related-work}}, does not address
the risk that a classical PAKE poses on its own.

This principle applies directly to classical Diffie-Hellman-based PAKEs, including CPace, SPAKE2,
and SPAKE2+, when deployed in the ordinary way, i.e., with the resulting session key confirmed or
used directly, rather than fed onward as an opaque input to a second PAKE stage as in
{{CPACEOQUAKE}}: their protocol messages are deterministic functions of a
password-derived generator and per-session exponents, so a quantum-capable attacker able to solve
the discrete logarithm or Diffie-Hellman problem can, for each candidate password, recompute the
generator, recompute the candidate shared secret from the recorded messages, and check it against
the verification signal described above. SPAKE2+ is a sharper case:
its password-derived offset is applied to fixed, standardized constant
points (commonly written M and N) shared by every server and session on a given group, rather than
to a fresh per-session generator as in CPace. Solving a single discrete logarithm instance for that
group -- e.g., the discrete log of M or N, using a quantum computer, even a slow one -- therefore
yields a capability reusable against any server using that group: a single live exchange with the
server, plus a confirmation or subsequent-traffic verification signal, is then enough to
brute-force the password offline with classical computation alone.

This principle applies equally to EKE-style PAKEs, including one-encryption (OEKE)
variants such as the KEM-based compiler OQUAKE: the first protocol flow
is a password-encrypted public key, so an attacker who recovers the password by breaking
the KEM's hardness assumption (D-MLWE, for the ML-KEM-based instantiation in this document) can
decrypt that flow and derive the identical session key an honest party would.
Concretely, an attacker that
can break the D-MLWE assumption can distinguish ML-KEM public keys and
ciphertexts from random bitstrings, and can therefore mount an offline
dictionary attack against the OQUAKE transcript. The hybrid protocols in {{CPACEOQUAKE}} prevent this
unless the attacker also breaks CPace.

## Identities {#identities}

Client and server identities are essential to authenticated key exchange protocols,
and PAKEs are no exception. This section discusses the role and importance of
identities in symmetric PAKEs. {{OQUAKE-PLUS}} does so for augmented PAKEs, where identities play a different role.

PAKEs are often analyzed in the universal composability (UC) framework,
which imposes several requirements on the protocols: (1) the existence
of a globally-unique session identifier associated with each protocol invocation,
and (2) unique party identifiers. Both are considered as inputs to PAKEs, along
with the password itself. In practice, however, computing or agreeing on session
and party identifiers is non-trivial and cumbersome. For example, agreeing on a
globally unique session identifier requires a protocol to run before the PAKE.
Moreover, assigning identifiers to parties -- especially in symmetric PAKE settings --
is problematic as there are rarely pragmatic choices to be made for each party's
identifier. IP addresses are not always unique, PKI or some other registry
mechanism for assigning names may not exist, and so on.

Intuitively, in symmetric settings, passwords are the only secret input to the
PAKE protocol; party identities are assumed to be public. As such, an adversary
is assumed to know these identifiers. Fortunately, there exists a UC
model in which symmetric PAKEs such as CPace are proven secure
without requiring party or session identifiers -- the bare PAKE
model {{?BARE-PAKE=DOI.10.1007/978-3-031-68379-4_6}}.
The UC bare PAKE model, and proof of security for CPace in this model,
demonstrate that PAKEs are universally composable without relying on
unique party or session identifiers. A proof that Tempo {{TEMPO}}, the basis
of OQUAKE, realizes the bare PAKE functionality has been reported by its
authors, but it has not been published yet.

As such, neither OQUAKE nor the protocols that build on it take a session identifier, and the
party identifiers U and S of the symmetric PAKEs are optional. Applications are free
to choose values for these identifiers if applicable, but they are not required for
security.

[[OPEN ISSUE: confirm that the bare PAKE analysis covers OQUAKE as specified, including aad
({{associated-data}}), and that the hybrid and augmented PAKEs inherit this property.]]

## Associated Data {#associated-data}

OQUAKE and the protocols that build on it bind the optional associated data aad into the final session
key and key confirmation values, but not into the first protocol message. A party
therefore needs aad only when it derives its session key: the responder of OQUAKE when it
calls Respond, and the initiator when it calls Finish. In CPaceOQUAKE and the augmented
PAKEs, both parties need aad only after the first round trip. This allows applications to
bind data that becomes known while the protocol runs, e.g., identifiers that the parties
exchange alongside the first protocol messages, in a setting where they are not known in
advance.

These protocols never send aad on the wire, so it does not change the
length of any protocol message. The application conveys it if needed, e.g., alongside a
protocol message, or both parties derive it from information that they already share.
Since aad is not authenticated until the session key is confirmed, a party MUST NOT act on
it before confirming the session key ({{overview}}).

The transcript hash th does not include aad directly. It depends on aad through the key
confirmation values that it covers, e.g., the tag h of OQUAKE, so two sessions with
different aad that otherwise agree obtain different th values. An application that
needs th itself to commit to aad can hash aad together with th.

Unlike public data that is bound from the first message on, aad cannot influence the first
message, so a party cannot use it, e.g., to choose which registration or password to use.
U and S serve that purpose.

[[OPEN ISSUE: The security analyses cited in this document do not cover aad yet. Binding aad
only into the final key and key confirmation values is believed not to affect the analysis of
OQUAKE and its compositions, but this needs to be confirmed. Unlike associated data that is
carried in protocol messages, as in CPace, aad keeps every message at a fixed length and adds
a single input to the functions that derive the session key.]]

## Timing Attacks and Tempo {#timing-and-tempo}

OQUAKE (without the fix from {{TEMPO}}) is subject to a timing attack
due to how the ML-KEM expands the key-generation seed (rho) to a matrix (A).
An internal function — SampleNTT — uses rejection sampling based on the seed
and therefore is variable time. In NoIC / OQUAKE, after a sender password-encrypts
a public key, an attacker can perform an offline dictionary attack based on
this key in the following way:

1. Password-decrypt the authenticated public key using a candidate password.
2. Time the seed-to-matrix expansion step using this candidate public key and
compare it against the known timing target.

The Tempo fix addresses this issue by ensuring that input to SampleNTT is not
secret-dependent. A BUA-sKEM whose seed expansion runs in constant time, such as one
based on FrodoKEM or Kopis, does not need this fix and uses Nrho = 0 instead, so that
OQUAKE masks its entire public key ({{ML-BUA-sKEM}}).

The Kemeleon encoding in ML-BUA-sKEM ({{ML-BUA-sKEM}}) raises the same issue, because
OQUAKE password-encrypts the encoded public key: if the time taken by `Kemeleon.EncodeEk`
or `Kemeleon.DecodeEk` depended on the key, an attacker could compare it against the timing
of candidate public keys obtained as in the steps above. Both functions therefore run in
constant time.

The transformation in {{OQUAKE-PLUS}} faces a similar issue, which that document addresses.

## Related Work {#related-work}

This section relates OQUAKE to existing standardized PAKEs and to the broader post-quantum
PAKE research literature, and addresses why this problem is not already solved, why it remains an
active research problem, and why the state of the art is nonetheless mature enough for CFRG to
engage with it.

### Existing Solutions and Their Gaps

OPAQUE-3DH and SPAKE2+ are standardized aPAKEs, and CPace {{CPACE}} is an
emerging symmetric PAKE, but all three are purely classical constructions: none provide
security against a quantum-capable attacker. NIST's post-quantum cryptography standardization
effort has, to date, produced key encapsulation mechanisms {{FIPS203}} and signature schemes, but
no PAKE. A seemingly obvious fix is to run an existing classical PAKE inside, or alongside, a
post-quantum or hybrid KEM already deployed at the transport layer (e.g., hybrid key exchange in
TLS 1.3). This does not solve the PAKE-specific problem: it protects the resulting session key
against a future quantum-capable attacker, but does nothing for the classical PAKE's own handshake
transcript. If that classical PAKE's underlying hard problem is later broken, the *password*
itself becomes retroactively recoverable from the harvested transcript, as detailed in
{{retroactive-recovery}}, independent of whatever post-quantum protection was applied to the
surrounding transport. This is the concrete gap that simply layering a post-quantum KEM around an
existing classical PAKE does not close, and it is the gap that this document and its companions address directly.

### Ongoing Research

[[EDITOR'S NOTE: remove in the final version of this document]]

The compiler techniques underlying OQUAKE's design are recent and remain under active
development. The KEM-to-PAKE compiler underlying OQUAKE {{ABJ25}} and the timing side-channel fix
required to use it safely with ML-KEM {{TEMPO}} were both
published in 2025. Kopis {{Kopis26}} is a recently proposed KEM based on Module Learning-with-Rounding and
nearly identical to Saber, whose public keys and ciphertexts are pseudorandom byte strings and whose
algorithms are efficient and constant time with respect to all inputs. A BUA-sKEM based on Kopis would use the identity
function as its public-key encoding instead of the Kemeleon encoding ({{deps-BUA-sKEM}}), but Kopis has not been standardized.
Concretely, {{TEMPO}} identifies and fixes a timing side channel in
OQUAKE's ML-KEM key-generation step (see {{timing-and-tempo}}) that was only discovered in 2025,
after OQUAKE's core compiler had already been analyzed, illustrating that this design space is
still being hardened rather than settled. Likewise, this document currently carries an open issue
regarding whether OQUAKE's proof of security extends to the UC bare PAKE model without requiring
party or session identifiers (see {{identities}}); a proof for Tempo has been reported
by its authors but has not yet been published. Finally,
no single compiler approach
has yet converged as the preferred solution across the range of use cases in {{use-cases}}: designs
optimized for long-lived passwords ({{use-cases-long-lived}}), the primary target of CPaceOQUAKE+ {{CPACEOQUAKE}}, make
different tradeoffs than designs optimized for, e.g., device pairing ({{use-cases-ephemeral}}).

# Readiness for CFRG Engagement

[[EDITOR'S NOTE: remove in the final version of this document]]

This document and its companions
include test vectors for each protocol they specify, generated by a
reference implementation, to support independent implementation and verification. The
remaining gaps identified above, most notably the unpublished bare-PAKE proof
extension and the open question of identity requirements, are well-scoped and do not call the core
design into question; they are the kind of item best resolved through the scrutiny that CFRG
engagement itself provides, rather than a prerequisite to starting that engagement.

# IANA Considerations

This document has no IANA actions.

--- back

# Deriving parameters {#params}

OQUAKE and the protocols that build on it each have their own security analysis, e.g., {{ABJ25}}, {{TEMPO}}, and {{VJWYMS25}}. These analyses include security proofs that, under a set of reasonable assumptions, upper-bound an attacker's advantage. The resulting bounds are typically loose and depend on many variables, such as the maximum number of queries that an attacker is allowed to make to each random oracle and the maximum number of PAKE sessions. For these reasons, these bounds are typically unsuitable for describing the concrete cost of an attack. However, with a few additional assumptions, we can obtain tight enough bounds that allow us to select concrete parameters. This appendix describes the method, which the documents that build on OQUAKE also use, and applies it to OQUAKE.

Most of the slack in these bounds is introduced in proof steps that require a computational hardness assumption to hold even when an attacker obtains many instances. For example, an attacker may break a certain protocol if it can solve even just one out of q instances of the Diffie-Hellman problem. The question is how much easier that makes the problem for the attacker. Proofs typically bound the advantage of the attacker as `q * advantage_single`, where `advantage_single` is the advantage an attacker obtains in breaking a single isolated instance in a given amount of time. However, this approach does not accurately describe all computational problems: breaking one of q instances may require almost as much effort as breaking an isolated instance. After all, it may be the case that there is a large fixed computational cost associated with breaking any instance, or the problem may be random self-reducible like the Diffie-Hellman problem.

We measure an attacker's resources by its running time t, which models the number of operations it can perform, including queries to random oracles and engaging in protocol sessions. A protocol has security level λ if, for every t ≤ 2^λ, every attacker running in time at most t has an advantage of at most t/2^λ (in distinguishing the protocol from a simulation around the ideal functionality). Note that, for PAKEs, an attacker can always perform one online password guess per session, which does not count against λ. We target a security level λ = 128 against both classical and quantum attackers. For computational problems whose best known attack has an estimated cost of 2^b operations, we assume that an attacker running in time t has advantage at most t/2^b.

For the parameter selection in this specification, we make some additional assumptions that tighten the bounds obtained by the security proofs. We keep all statistical terms unchanged, but we tighten computational terms like `q * advantage` to `1 * advantage` if they satisfy all of the following conditions:

- The advantage describes an attack against a computational hardness assumption. This excludes, e.g., finding a collision in the output of a random oracle.
- The number q only counts the positions in which a proof may place a challenge instance for the attacker, such as sessions or random oracle queries. This excludes, e.g., a square-root loss in the quantum random oracle model.
- The computational hardness assumption is one for which we know that solving one of q instances is not significantly easier than solving an isolated instance. This holds for the Diffie-Hellman problem due to random self-reducibility, and for ML-KEM by the structure of the best known attacks.

Note that the resulting security levels are therefore estimates rather than proven bounds.

It is currently hard to obtain concrete protocol security estimates against quantum attackers, so we choose to be conservative: we use the Q0 quantum core-SVP metric {{AS22}} to estimate the cost 2^b of the best known quantum attack on ML-KEM. For classical attackers, we use the classical equivalent, which is C0 core-SVP {{Ogilvie26}} {{CMST25}}; see {{ADPS16}} for the core-SVP methodology. Given that the security proofs are in the classical random oracle model, and that their UC security does not carry over to quantum attackers {{BJ26}}, we use a heuristic to estimate security against quantum attackers: we consider a quadratic speed-up {{Grover96}} for random oracle terms in which the attacker must find a value matching a target, but we do not consider a speed-up related to collision finding since quantum collision search is not known to be cheaper than classical collision search once the cost of quantum random access memory is taken into account {{Bernstein09}}.

## Conventions {#params-conventions}

In the subsections below, the following values count the attacker's queries:

- `q_ses`: the number of sessions.
- `q_H1` and `q_H2`: the numbers of queries to the two random oracles of OQUAKE's Feistel network, which derive T_pad and s_pad.

The sum of all `q_*` values, including those that other documents define for the protocols that build on OQUAKE, is at most t.
A term meets the target if it is at most t/2^128 for every t up to 2^128.
In particular, a term t^k / 2^n meets the target if n >= 128 * k.
Note that we ignore small constant factors.

## Parameters for OQUAKE {#params-oquake}

In the analysis below, we require estimates for the hardness of ML-KEM.
{{tab-mlkem-costs}} lists the costs 2^b of the best known attacks on ML-KEM that we use, from {{Ogilvie26}} (C0) and {{AS22}} (Q0).

| Parameter set | b against classical attackers (C0) | b against quantum attackers (Q0) |
|---|---|---|
| ML-KEM-512 | 120.3 | 99.7 |
| ML-KEM-768 | 172.3 | 150.0 |
| ML-KEM-1024 | 236.7 | 208.4 |
{: #tab-mlkem-costs title="Estimated log2 cost b of the best known attacks on ML-KEM"}

The analysis of NoIC {{ABJ25}}, applied to the split public key of OQUAKE as in {{TEMPO}}, gives a bound with the following terms.

- BUA-sKEM security: the one-wayness, anonymity, and public key uniformity advantages of the BUA-sKEM are multiplied by `q_ses * q_H1 * q_H2`. These factors count positions for a challenge instance, so we tighten these terms as described in {{params}}. The underlying KEM then needs b >= 128 against both classical and quantum attackers. Both ML-KEM-768 and ML-KEM-1024 achieve this, but ML-KEM-512 does not.
- Attacker-chosen seeds: in an active attack, the responder encapsulates to a public key whose seed rho was chosen by the attacker. The reduction in {{TEMPO}} loses a factor equal to the number of seeds tried by the attacker because they may pick the most favorable of many matrices. We are not aware of any attacks that benefit from this choice, but we choose to be conservative in this regard. This term does not apply to a BUA-sKEM with Nrho = 0, such as one based on FrodoKEM or Kopis ({{ML-BUA-sKEM}}), since the seed is masked together with the rest of the public key. As a margin in case such an attack is found, this document prefers configurations that use ML-KEM-1024 ({{configurations}}): without tightening this term, ML-KEM-1024 still achieves approximately 118 bits of security against classical and 104 bits against quantum attackers, compared with 86 and 75 bits for ML-KEM-768, respectively.
- Public key encoding: the public key uniformity advantage also includes the statistical distance between encoded KEM public keys and uniform bytestrings, contributed by the BUA-sKEM's public-key encoding ({{deps-BUA-sKEM}}). An attacker can test this once per password guess, so this distance must be at most 2^-128 per public key. This treats the encoding's statistical distance separately from the public key uniformity of the base KEM itself. In the paper, this would require an additional game hop that replaces all encoded public keys by uniform byte strings at a cost of at most t times the per-key distance. For ML-BUA-sKEM, whose encoding is Kemeleon.EncodeEk, this holds when we set Kemeleon's statistical distance parameter (Kemeleon.t) to at least 132 (Kemeleon allows values that match 76 + 8x). A base KEM whose public keys are already uniform uses the identity encoding, for which this distance is zero.
- Decryption failure: the term `q_ses * δ` requires a failure probability δ of at most 2^-128. ML-KEM's failure probability is below 2^-138 for all parameter sets {{FIPS203}}.
- Randomness s: the proof requires that each message (s, T) sent by an attacker corresponds to at most one password guess. This fails when one of the attacker's hash outputs matches one of the roughly t^2 hash values it obtained earlier, which happens with probability approximately t^3 / 2^(8 * Nr), where s has Nr bytes. We treat this as a search for one of these roughly t^2 target values, which a quantum attacker succeeds in with probability approximately t^4 / 2^(8 * Nr). To achieve a security level of 128 against quantum attackers, we need Nr >= 64.
- Tag h: collisions between tags occur with probability `t^2 / 2^(8 * Nkc)`, which requires Nkc >= 32 for a security level of 128. There is no quantum speed-up here.
- The remaining terms are negligible.

[[EDITOR'S NOTE: The bound in {{ABJ25}} includes the encoding's statistical distance in the public key uniformity advantage, which is multiplied by `q_ses * q_H1 * q_H2`. The requirement on the public key encoding above assumes a proof with a separate game hop for this distance, which still needs to be written down.]]


# Message Encodings {#encodings}

The main body of this document describes the protocol in terms of abstract
protocol messages, represented as tuples of named fields. This appendix specifies
the concrete byte-level encoding of these messages, and of the public context.
This encoding is the default, and is the encoding to which the test vectors in
this document correspond. An implementation that does not define its own mapping
MUST serialize and parse messages exactly as specified here.

A specification that maps OQUAKE, or a protocol that builds on it, onto a particular transport MAY instead
define its own framing for protocol messages, subject to the requirements in
{{transport-mappings}}. The encoding of the public context is not subject to that
allowance: public_context is an input to key derivation, so it MUST be encoded
exactly as specified in {{public-context-encoding}} regardless of the transport.

The functions `lv_encode` and `lv_decode` are defined in {{notation-and-terminology}}.
Parsing a message MUST fail if the input does not have the expected length or
framing.

## Public Context Encoding {#public-context-encoding}

The `EncodePublicContext` function (see {{overview}}) encodes three optional
inputs, the party identifiers U and S and the transcript hash prev_th of a preceding
protocol stage, into a single byte string, encoding each with `lv_encode`. Each input
defaults to None, which is encoded as `lv_encode(b"")`. Applications provide U and S;
prev_th is set only by a protocol that runs OQUAKE after another PAKE ({{building}}).

~~~
EncodePublicContext

Input:
- U and S, optional client and server identifiers, byte strings
- prev_th, optional transcript hash of a preceding protocol stage, a byte string

Output:
- public_context, the encoded public context, a byte string

def EncodePublicContext(U=None, S=None, prev_th=None):
  public_context = lv_encode(U) || lv_encode(S) || lv_encode(prev_th)
  return public_context
~~~

EncodePublicContext MUST fail if any of its inputs or its output is longer than
65535 bytes, since the protocols encode the public_context with `lv_encode` in key derivation.

## OQUAKE Message Encoding {#oquake-encoding}

The OQUAKE initiator message `(s, T, rho)`, produced by OQUAKE.Init and consumed by
OQUAKE.Respond ({{oquake}}), is encoded as:

~~~
init_msg = s || T || rho
~~~

where `s` has `Nr` bytes, `T` has `BUA-sKEM.Nt` bytes, and `rho` has `Nrho`
bytes. On receipt, the fields are recovered as
`s = init_msg[0 : Nr]`,
`T = init_msg[Nr : Nr + BUA-sKEM.Nt]`, and
`rho = init_msg[Nr + BUA-sKEM.Nt : Nr + BUA-sKEM.Nt + Nrho]`.

The OQUAKE responder message `(ct, h)`, produced by OQUAKE.Respond and consumed by
OQUAKE.Finish, is encoded as:

~~~
resp_msg = ct || h
~~~

where `ct` has `BUA-sKEM.Nct` bytes and `h` has `Nkc` bytes. On receipt,
`ct = resp_msg[0 : BUA-sKEM.Nct]` and `h = resp_msg[BUA-sKEM.Nct :]`.

# Transport Mappings {#transport-mappings}

The encodings in {{encodings}} present each protocol message as a single
contiguous byte string. Some transports cannot carry a message of that size in one
protocol data unit. A specification that maps OQUAKE, or a protocol that builds on it, onto such a transport
can define its own framing, including carrying the fields of a single protocol message
in more than one transport message or PDU. This is possible because no value derived
by these protocols depends on how a message is framed: every key, confirmation value,
and transcript hash is computed from individual named fields -- in OQUAKE, `s`, `T`, `rho`,
`ct`, `h`, the public_context, and aad --
and never from the concatenated message as a whole.
Re-framing a message therefore cannot change any derived value, and does not
affect the security analysis of the protocol.

Such a mapping MUST satisfy the following requirements.

1. The value of every field supplied to and recovered from the protocol functions
   in the main body of this document MUST be identical to the value that the
   encoding in {{encodings}} would have produced or consumed. In particular, the
   mapping MUST NOT reorder, pad, truncate, or otherwise transform field values.
2. A party MUST have received every field of a protocol message before invoking
   the function that consumes that message. An implementation MUST NOT act on a
   partially received message, and in particular MUST NOT begin key confirmation,
   derive an application key, or emit any protocol message in response to one.
3. The mapping MUST detect a message whose fields are missing, duplicated, or of
   incorrect length, and MUST abort in that case, providing the same protection as
   the length and framing checks required by {{encodings}}.
4. The mapping MUST NOT alter the number of protocol messages, the direction in
   which each is sent, or the order in which they are processed. Only the framing
   of a message is at the mapping's discretion.
5. The public context MUST be encoded as specified in {{public-context-encoding}},
   since it is an input to key derivation.

Splitting a message across PDUs neither reduces the number of round trips nor
reduces the total number of octets sent; it redistributes octets across PDUs so
that each fits within the transport's limit. The number of round trips is a
property of the protocol itself and cannot be changed by a mapping. A mapping that
needs to avoid transport-layer fragmentation should therefore choose split points
that keep each PDU within the limit, rather than expecting a net saving.

# Test Vectors {#test-vectors}

This section contains test vectors for ML-BUA-sKEM and OQUAKE.
Each test vector lists the inputs, the randomness that each step consumes, intermediate values, the protocol messages, and the outputs.
Byte strings are encoded in hexadecimal.
The randomness used to generate these test vectors corresponds to the following labels:

- keygen_seed: the concatenation of the seeds d and z of ML-KEM.KeyGen in BUA-sKEM.KeyGen
- kemeleon_m: the value m in Kemeleon.EncodeEk, added for each polynomial of the encapsulation key in BUA-sKEM.KeyGen (in decimal)
- encaps_m: the randomness m of ML-KEM.Encaps in BUA-sKEM.Encaps
- oquake_r: the value r sampled in OQUAKE.Init
- random_key: the key returned by OQUAKE.Finish when key confirmation fails

The intermediate values are listed by the following labels:

- oquake_upk: the BUA-sKEM public key generated in OQUAKE.Init
- oquake_k: the BUA-sKEM shared secret in OQUAKE
- oquake_key and oquake_th: the key and transcript hash output by OQUAKE

## ML-BUA-sKEM {#tv-ml-bua-skem}

These test vectors list the randomness of ML-BUA-sKEM.KeyGen and ML-BUA-sKEM.Encaps, the public
key upk output by KeyGen, and the ciphertext ct and shared secret k output by Encaps.

### ML-BUA-sKEM-768

{::include poc/vectors/ml-bua-skem-768.md}

### ML-BUA-sKEM-1024

{::include poc/vectors/ml-bua-skem-1024.md}

## OQUAKE {#tv-oquake}

This test vector uses the configuration `oquake-mlbuaskem1024`.

{::include poc/vectors/oquake-mlbuaskem1024.md}

### OQUAKE with KDF-TurboSHAKE256

This test vector uses the configuration `oquake-mlbuaskem1024-turboshake256`.

{::include poc/vectors/oquake-mlbuaskem1024-turboshake256.md}

<!--

# Acknowledgments
{:numbered="false"}

TODO acknowledge.
-->
