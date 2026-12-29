---
title: "OQUAKE+: An Augmented Post-Quantum Password-Authenticated Key Exchange"
abbrev: "OQUAKE+"
category: info

docname: draft-vos-cfrg-oquake-plus-latest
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
  OQUAKE:
    title: "OQUAKE: A Post-Quantum Password-Authenticated Key Exchange"
    target: https://datatracker.ietf.org/doc/draft-vos-cfrg-oquake/
    date: false
    seriesinfo:
      Internet-Draft: draft-vos-cfrg-oquake-latest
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
  FIPS203:
    title: "Module-Lattice-Based Key-Encapsulation Mechanism Standard"
    target: https://csrc.nist.gov/pubs/fips/203/final
    date: Aug, 2024
    author:
      -
        org: National Institute of Standards and Technology (NIST)

informative:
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
  Gu24:
    title: "New Paradigms For Efficient Password Authentication Protocols"
    target: https://www.escholarship.org/uc/item/7qm0220s
    author:
      -
        name: Yanqi Gu
  LLH24:
    title: "Efficient Asymmetric PAKE Compiler from KEM and AE"
    target: https://eprint.iacr.org/2024/1400
    author:
      -
        name: You Lyu
      -
        name: Shengli Liu
      -
        name: Shuai Han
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


--- abstract

This document specifies OQUAKE+, a post-quantum augmented password-authenticated key exchange
(PAKE) protocol. OQUAKE+ is suitable for client-server settings where only
one party (the client) knows the password, and the server stores a verifier for it. It takes three
messages and provides security against a quantum-capable attacker.

OQUAKE+ is obtained by applying a transformation to OQUAKE, a post-quantum symmetric PAKE. This
document defines that transformation, which consists of registration and password confirmation, so that it
can also be applied to other symmetric PAKEs that share OQUAKE's interface. It also
provides recommended configurations for OQUAKE+.

--- middle

# Introduction

Asymmetric (or Augmented) Password Authenticated Key Exchange (aPAKE)
protocols are designed to provide password authentication and
mutually authenticated key exchange in a client-server setting
without relying on a public key infrastructure (PKI) and without
disclosing passwords to servers or other entities other than the client
machine. The only stage where PKI is required is during a client's registration.
OPAQUE-3DH {{?OPAQUE=I-D.irtf-cfrg-opaque}} and SPAKE2+ {{?SPAKE2PLUS=RFC9383}}
are two examples of specified aPAKE protocols. Neither provides security against a quantum-capable
attacker; see {{Section 9.2 of OQUAKE}}.

This document specifies OQUAKE+, a post-quantum aPAKE. It is built from the post-quantum symmetric
PAKE OQUAKE {{OQUAKE}} in two steps:

1. {{apake-transform}} defines a PAKE-to-aPAKE transformation, which adds registration and password
   confirmation to a symmetric PAKE.
2. {{oquakeplus}} applies this transformation to OQUAKE, which yields OQUAKE+.

This document specifies only what OQUAKE+ adds to OQUAKE, so an implementer needs both documents;
{{from-oquake}} lists what it takes from {{OQUAKE}}. {{CPACEOQUAKE}} applies the same transformation
to a hybrid of CPace and OQUAKE. {{Section 2 of OQUAKE}} compares the use cases of these protocols.

# Conventions and Definitions

{::boilerplate bcp14-tagged}

## Definitions from OQUAKE {#from-oquake}

This document uses the following definitions from {{OQUAKE}} without repeating them.

| Definition | Specified in |
|---|---|
| Notation and pseudocode, including `random`, `XOR`, `lv_encode`, `lv_decode`, and `None` | {{Section 3.1 of OQUAKE}} |
| KEM syntax: Encaps, Decaps, Nct, and Npk | {{Section 4.1 of OQUAKE}} |
| BUA-sKEM, ML-BUA-sKEM-768, and ML-BUA-sKEM-1024 | {{Section 4.2 of OQUAKE}} |
| KDF: Extract, Expand, Nx, HKDF-SHA-256, and KDF-TurboSHAKE256 | {{Section 4.3 of OQUAKE}} |
| Common PAKE interface: PRS, U, S, aad, public_context, and session key | {{Section 5 of OQUAKE}} |
| Transcript hash th and the function TH | {{Section 5.1 of OQUAKE}} |
| Use of th and DST by an outer protocol | {{Section 5.2 of OQUAKE}} |
| OQUAKE.Init, OQUAKE.Respond, and OQUAKE.Finish | {{Section 6 of OQUAKE}} |
| Configuration identifiers, and the DST derived from them | {{Section 7.1 of OQUAKE}} |
| EncodePublicContext and the OQUAKE message encodings | {{Appendix B of OQUAKE}} |
| Requirements for transport mappings | {{Appendix C of OQUAKE}} |
{: #tab-from-oquake title="Definitions from OQUAKE"}

# Cryptographic Dependencies {#crypto-deps}

In addition to the dependencies of OQUAKE, a BUA-sKEM and a KDF, OQUAKE+ has two dependencies:

- Key Encapsulation Mechanism (KEM) with key derivation from a seed; {{deps-kem}}
- Key Stretching Function (KSF); {{deps-ksf}}

## Key Encapsulation Mechanism with Key Derivation {#deps-kem}

Password confirmation uses an IND-CCA-secure KEM with key
derivation from a seed. It provides the KEM functions of {{OQUAKE}}, with the following function in place of KeyGen:

- DeriveKeyPair(seed): Deterministic algorithm to derive a key pair
  `(sk, pk)` from the byte string `seed`, where `seed` MUST have `Nseed` bytes.
- Nseed: The length in bytes of the seed used to derive a key pair.

The configurations
in this document ({{configurations}}) use ML-KEM-768 and ML-KEM-1024 {{FIPS203}}, for which
DeriveKeyPair uses the seed directly: it is `KeyGen_internal(seed[0:32], seed[32:64])`.

## Key Stretching Function {#deps-ksf}

This specification makes use of a Key Stretching Function (KSF), which is a slow
and expensive cryptographic hash function with the following API:

- Stretch(msg, salt, L): Apply a key stretching function to stretch the input `msg`
and salt `salt`, hardening it against offline dictionary attacks. This function also
needs to satisfy collision resistance. The output is a string of L bytes.

The configurations in this document use Argon2id {{!ARGON2=RFC9106}} as the KSF, with the
parameters of its SECOND RECOMMENDED option ({{Section 4 of ARGON2}}): m = 2^16 KiB of
memory, t = 3 passes, and p = 4 lanes. For Argon2id with memory m, t passes, and p lanes,
`Stretch(msg, salt, L)` is `Argon2(P = msg, S = salt, p, T = L, m, t, v = 0x13, K = "",
X = "", y = 2)` as defined in {{Section 3.2 of ARGON2}}. The KSF remains a configuration
parameter, so that a configuration with a different KSF or different KSF parameters can
be defined if Argon2id or its parameters need to change ({{configurations}}). A different
choice of KSF parameters always results in a different configuration identifier, and
therefore a different DST.

Some deployments may want to choose KSF parameters per user, e.g., to raise them over
time. Such parameters would have to reach the client, e.g., together with the salt, and
the client would need to enforce a minimum that it does not go below, since an attacker
that can change the parameters can weaken them. This document does not specify such a
mechanism.

# PAKE-to-aPAKE Transformation {#apake-transform}

The transformation transforms a symmetric PAKE into an asymmetric (augmented) PAKE, in which the
server stores a verifier for the client's password, instead of the password itself.
It is a close variant of the `augmented PAKE' constructions presented in {{LLH24}} and in {{Gu24}}.
The symmetric PAKE implements the common interface of {{OQUAKE}}, and the transformation uses only
the session key and the transcript hash that it outputs.
The functions in this section use the configuration's PC-KDF, PC-KSF, and KEM as their KDF, KSF, and KEM,
whereas the symmetric PAKE uses the PAKE-KDF ({{configurations}}).

The verifier consists of three parts, derived from the output of a key stretching function on the client's password and a random secret.
The first Nv bytes of the KSF output are denoted v, which makes up the first part of the verifier.
The remaining Nsec bytes, which we call pw_secret, are combined with reg_secret, a secret random value generated at registration, to derive a KEM key pair.
The public key of this key pair and reg_secret are the second and third parts of the verifier.
This KEM does not have to be a BUA-sKEM.
The client also derives an export secret from pw_secret and reg_secret ({{export-key}}), which the server does not learn.

In each session, the client and server first run the symmetric PAKE with v instead of the PRS, yielding session key SK and transcript hash th.
The server then uses SK, th, the KEM public key pk, and reg_secret to challenge the client to prove knowledge of pw_secret ({{pwconf}}).
Password confirmation relies on SK for confidentiality, so it cannot be used as a standalone protocol and SHOULD NOT be used outside of this transformation.

~~~ aasvg
            Client                      Server
              |                           |
              |     +--------------+      |
              |     |  Symmetric   |      |
       v ---->+---->|     PAKE     |<-----+<---- v
              |     +--------------+      |
              |            |              |
              |          SK, th           |
              |            |              |
              |     +--------------+      |
              |     |   Password   |      |
pw_secret --->+---->| confirmation |<-----+<---- pk, reg_secret
              |     +--------------+      |
                       |        |
  client_key, th, <----+        +----> server_key, th
  export_secret
~~~

## Offline Registration

This subsection specifies functions for generating a verifier and
a protocol for registering clients.

### Generating Verifiers {#gen-verifiers}

Verifiers are random-looking values derived from password-related strings from which it is computationally impractical to derive the password-related string.
To make verifiers unique between different users with the same password or servers that they interact with, we employ a salt, a user account identifier, and an optional server identifier.
The same identifiers also make up the public_context of each session ({{asymmetric-identities}}).
GenVerifierMaterial first compresses PRS, U, and S with the KDF, so that the KSF
takes a fixed-length input. The material required for the verifier is generated as follows:

~~~
GenVerifierMaterial

Input:
- PRS, password-related string, a byte string
- salt, client-specific salt, a byte string
- U and S, client and server identifiers

Output:
- v, the first part of the verifier, a byte string of Nv bytes
- pw_secret, a password-derived secret, a byte string of Nsec bytes

Parameters:
- KEM, a KEM instance
- KDF, a KDF instance
- KSF, a parameterized KSF instance
- DST, domain separation tag, a byte string

def GenVerifierMaterial(PRS, salt, U, S):
  ksf_input = KDF.Extract(DST || "KSF", lv_encode(PRS) ||
                          lv_encode(U) || lv_encode(S))
  material = KSF.Stretch(ksf_input, salt, Nv + Nsec)
  v = material[0:Nv]
  pw_secret = material[Nv:Nv + Nsec]
  return v, pw_secret
~~~

The KEM key pair is derived from pw_secret and reg_secret as follows:

~~~
DeriveKEMSeed

Input:
- pw_secret, a password-derived secret, a byte string of Nsec bytes
- reg_secret, a secret random value of 32 bytes

Output:
- kem_seed, the seed for KEM.DeriveKeyPair, a byte string of KEM.Nseed bytes

Parameters:
- KEM, a KEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def DeriveKEMSeed(pw_secret, reg_secret):
  prk = KDF.Extract(pw_secret, DST || "KEMSeed" || reg_secret)
  kem_seed = KDF.Expand(prk, DST || "kem_seed", KEM.Nseed)
  return kem_seed
~~~

The client's export secret ({{export-key}}) is derived from pw_secret and reg_secret as follows:

~~~
DeriveExportSecret

Input:
- pw_secret, a password-derived secret, a byte string of Nsec bytes
- reg_secret, a secret random value of 32 bytes

Output:
- export_secret, the client's export secret, a byte string of KDF.Nx bytes

Parameters:
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def DeriveExportSecret(pw_secret, reg_secret):
  export_salt = KDF.Expand(reg_secret, DST || "ExportKey", KDF.Nx)
  export_secret = KDF.Extract(export_salt, pw_secret)
  return export_secret
~~~

Applications do not use export_secret directly. They derive keys from it with Export,
which, like the exporter of TLS 1.3 ({{Section 7.5 of ?RFC8446}}), takes a label, a context,
and an output length:

~~~
Export

Input:
- export_secret, the client's export secret, a byte string of KDF.Nx bytes
- label, a byte string that identifies the use of the exported key
- context, optional context for the exported key, a byte string
- L, the length of the exported key in bytes

Output:
- exported_key, a byte string of L bytes

Parameters:
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Export(export_secret, label, context, L):
  info = DST || "Export" || lv_encode(label) || lv_encode(context)
  exported_key = KDF.Expand(export_secret, info, L)
  return exported_key
~~~

To derive the verifier (v, pk, reg_secret), along with the client's export secret, we use the following function:

~~~
GenVerifier

Input:
- PRS, password-related string, a byte string
- salt, client-specific salt, a byte string
- U and S, client and server identifiers

Output:
- v, the first part of the verifier, a byte string of Nv bytes
- pk, the second part of the verifier, a KEM public key
- reg_secret, the third part of the verifier, a secret random value of 32 bytes
- export_secret, the client's export secret, a byte string of KDF.Nx bytes

Parameters:
- KEM, a KEM instance

def GenVerifier(PRS, salt, U, S):
  v, pw_secret = GenVerifierMaterial(PRS, salt, U, S)
  reg_secret = random(32)
  (sk, pk) = KEM.DeriveKeyPair(DeriveKEMSeed(pw_secret, reg_secret))
  export_secret = DeriveExportSecret(pw_secret, reg_secret)
  return v, pk, reg_secret, export_secret
~~~

The server MUST store pk and reg_secret; it MUST NOT store pw_secret.
The client keeps export_secret, if it uses one, and MUST NOT send it to the server.
A fresh reg_secret MUST be generated for each registration.
The server sends reg_secret to the client only in encrypted form during password confirmation ({{pwconf}}), so the client does not need to store it.

Because the KSF is deliberately expensive, a client MAY compute (v, pw_secret) once and store it in place of PRS, and use the stored values instead of calling GenVerifierMaterial when initiating the protocol.
The stored (v, pw_secret) SHOULD be protected in the same way as PRS, since it allows authenticating as the client to that server.

### Client Registration

The registration phase consists of one message sent from the client to the server. This message
contains the verifier (v, pk, reg_secret) and a 32-byte salt.
The server stores this information corresponding to the client for future use in the verification flow.
This phase requires a secure channel from client to server in order to transfer the verifier.
The salt can be sent in plain text.
In some cases, there may not be a secure channel, but the server may already know the password.
In such cases, the server MAY instead choose the salt, compute the verifier on behalf of the client using GenVerifier, store it, and erase the password, pw_secret, and export_secret.
Since such a server knew the export secret, the client SHOULD NOT rely on keys exported from such a registration ({{export-key}}).

We recommend that the salt is a random byte string: `salt = random(32)`.
The client needs the salt before it sends its first protocol message, since the symmetric PAKE already runs over v.
It can store the salt, or derive it from some client-specific value that it knows and can retain locally.
Otherwise, it obtains the salt from the server, which can send it in plain text, in an additional round trip before the protocol starts.
That round trip requires the client to first identify its registration to the server.

A high level flow overview of the registration flow is below.

~~~aasvg
Client: PRS, salt, U, S              Server: N/A
       ---------------------------------------
 (v, pk, reg_secret) = GenVerifier(PRS, salt, U, S)
            |                           |
            | salt,v,pk,reg_secret,U,S  |
            |-------------------------->|
            |                           |
            |                Store (salt, v, pk, reg_secret, U, S)
            |                           |
       ---------------------------------------
~~~

## Password Confirmation {#pwconf}

Password confirmation is a challenge-response exchange after the symmetric PAKE finishes.
Both parties input the key SK and the transcript hash th output by the symmetric PAKE.
The server must also input the client's registered public key pk and reg_secret, while the client inputs the corresponding pw_secret.
The server creates a challenge in the form of a KEM ciphertext encapsulated for that pk, which it encrypts together with reg_secret using SK.
The client decrypts both using SK and proves that it can decapsulate the ciphertext.
It does so by deriving the KEM's secret decapsulation key from pw_secret and reg_secret.
Since reg_secret reaches the client in encrypted form, the time the client takes to derive the KEM key pair does not help an attacker that does not know the verifier to perform offline password guessing ({{timing}}).
The challenge also contains client_confirm, which depends on SK and on the encapsulated key.
It lets the client check that the server knows both, which requires the full verifier (v, pk, reg_secret) or the password.

The state returned by Challenge holds the server's candidate session key.
This key MUST NOT be released to the calling application, used to protect traffic, or otherwise acted upon before Verify has confirmed the client's response.
Implementations SHOULD keep the state opaque so that server_key is reachable only as the return value of Verify.

~~~
PC.Challenge

Input:
- SK, the key output by the symmetric PAKE, a byte string
- th, the transcript hash output by the symmetric PAKE, a byte string
- pk, part of the client's registered verifier, a KEM public key
- reg_secret, part of the client's registered verifier, a byte string of 32 bytes

Output:
- state, opaque state for the server to store
- challenge, a protocol message for the server to send to the client

Parameters:
- KEM, a KEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Challenge(SK, th, pk, reg_secret):
  (k, c) = KEM.Encaps(pk)
  r = KDF.Expand(SK, DST || "OTP", Nct + 32)
  enc_c = XOR(c || reg_secret, r)

  prk_pc = KDF.Extract(SK, DST || "PC" || th || enc_c || k)
  client_confirm = KDF.Expand(prk_pc, DST || "client_confirm", Nkc)
  server_confirm = KDF.Expand(prk_pc, DST || "server_confirm", Nkc)
  server_key = KDF.Expand(prk_pc, DST || "key", Nkey)

  th_out = TH("PC", th, enc_c, client_confirm, server_confirm)
  challenge = (enc_c, client_confirm)

  return State(server_confirm, server_key, th_out), challenge
~~~

The client decrypts the KEM ciphertext and reg_secret using SK, re-derives the KEM key pair from pw_secret and reg_secret, and decapsulates the ciphertext to derive the password confirmation values and its session key.
It aborts if the server-provided confirmation value does not match its own.
Otherwise, it returns its session key, its own confirmation value, the transcript hash, and its export secret, which it derives only after client_confirm verifies.

~~~
PC.Respond

Input:
- SK, the key output by the symmetric PAKE, a byte string
- th, the transcript hash output by the symmetric PAKE, a byte string
- pw_secret, the password-derived secret output by GenVerifierMaterial, a byte string of Nsec bytes
- challenge, the server's password confirmation challenge

Output:
- client_key, a byte string of Nkey bytes
- server_confirm, a protocol message for the client to send to the server, a byte string of Nkc bytes
- th, transcript hash, a byte string of KDF.Nx bytes
- export_secret, the client's export secret, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

Parameters:
- KEM, a KEM instance
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def Respond(SK, th, pw_secret, challenge):
  (enc_c, client_confirm_target) = challenge

  r = KDF.Expand(SK, DST || "OTP", Nct + 32)
  c_and_secret = XOR(enc_c, r)
  c = c_and_secret[0:Nct]
  reg_secret = c_and_secret[Nct:Nct + 32]

  (sk, pk) = KEM.DeriveKeyPair(DeriveKEMSeed(pw_secret, reg_secret))

  try:
    k = KEM.Decaps(c, sk)
  catch DecapsError:
    raise AuthenticationError

  prk_pc = KDF.Extract(SK, DST || "PC" || th || enc_c || k)
  client_confirm = KDF.Expand(prk_pc, DST || "client_confirm", Nkc)
  if client_confirm != client_confirm_target:
    raise AuthenticationError

  server_confirm = KDF.Expand(prk_pc, DST || "server_confirm", Nkc)
  client_key = KDF.Expand(prk_pc, DST || "key", Nkey)
  th_out = TH("PC", th, enc_c, client_confirm, server_confirm)
  export_secret = DeriveExportSecret(pw_secret, reg_secret)

  return client_key, server_confirm, th_out, export_secret
~~~

Upon receipt of the response, the server validates that the password confirmation
value matches its own value. If the value does not match, the server aborts.
Otherwise, the server outputs its session key and the transcript hash.

~~~
PC.Verify

Input:
- state, opaque state produced by Challenge
- server_confirm_target, the client's response, a byte string

Output:
- server_key, a byte string of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

def Verify(state, server_confirm_target):
  (server_confirm, server_key, th_out) = state
  if server_confirm != server_confirm_target:
    raise AuthenticationError
  return server_key, th_out
~~~

# The OQUAKE+ Protocol {#oquakeplus}

OQUAKE+ is the augmented PAKE obtained by applying the transformation of {{apake-transform}} to OQUAKE.
The client initiates OQUAKE, and the server sends its password confirmation challenge together with its OQUAKE response, so the protocol consists of three messages.

A high level overview of OQUAKE+ is below.

~~~aasvg
Client: PRS,salt,U,S,aad               Server: v,pk,reg_secret,
                                               U,S,aad
          ----------------------------------------
ctx, msg1 = OQUAKE+.Init(                      |
  PRS,salt,U,S)                                |
            |               msg1               |
            |--------------------------------->|
            |                                  |
            |                 ctx, msg2 = OQUAKE+.Respond(
            |                   v,U,S,aad,msg1,pk,reg_secret)
            |                                  |
            |               msg2               |
            |<---------------------------------|
            |                                  |
client_key, msg3, th, export_secret =          |
  OQUAKE+.Finish(ctx,msg2,aad)                 |
            |                                  |
            |               msg3               |
            |--------------------------------->|
            |                                  |
            |    server_key, th = OQUAKE+.Verify(ctx,msg3)
            |                                  |
          ----------------------------------------
      output client_key, th             output server_key, th
~~~

OQUAKE+ is parameterized by a BUA-sKEM, KEM, KDF, and KSF; see {{configurations}} for the RECOMMENDED configurations.
The byte-level encoding of the OQUAKE+ protocol messages is specified in {{encodings}}.

## Initiation

Init derives the verifier material from the client's password ({{gen-verifiers}}) and initiates OQUAKE with v in place of PRS.
The client and server identifiers used at registration also make up the public_context ({{asymmetric-identities}}).

~~~
OQUAKE+.Init

Input:
- PRS, password-related string, a byte string
- salt, client-specific salt, a byte string
- U and S, client and server identifiers used at registration

Output:
- state, opaque state for the initiator to store
- msg, a protocol message for the initiator to send to the responder

Parameters:
- OQUAKE, parameterized instance of OQUAKE

def Init(PRS, salt, U, S):
  (v, pw_secret) = GenVerifierMaterial(PRS, salt, U, S)
  public_context = EncodePublicContext(U, S)
  ctx, msg = OQUAKE.Init(v, public_context, None)
  return State(ctx, pw_secret), msg
~~~

## Response

The server responds to OQUAKE and challenges the client to confirm its password.
As described in {{pwconf}}, the server_key held in the returned state MUST NOT be used before Verify succeeds.

~~~
OQUAKE+.Respond

Input:
- v, part of the client's registered verifier, a byte string of Nv bytes
- U and S, client and server identifiers used at registration
- aad, optional associated data, a byte string
- init_msg, the initiator's protocol message
- pk, part of the client's registered verifier, a KEM public key
- reg_secret, part of the client's registered verifier, a byte string of 32 bytes

Output:
- state, opaque state for the server to store values to complete the protocol
- resp_msg, a protocol message for the responder to send to the initiator

Parameters:
- OQUAKE, parameterized instance of OQUAKE
- PC, password confirmation

def Respond(v, U, S, aad, init_msg, pk, reg_secret):
  public_context = EncodePublicContext(U, S)
  oquake_resp, SK, th = OQUAKE.Respond(v, public_context, None, aad,
                                       init_msg)
  state, challenge = PC.Challenge(SK, th, pk, reg_secret)
  resp_msg = (oquake_resp, challenge)
  return state, resp_msg
~~~

## Finish {#oquakeplus-finish}

As part of Finish, the client finishes OQUAKE and responds to the password confirmation challenge.
It raises an AuthenticationError if password confirmation fails.

~~~
OQUAKE+.Finish

Input:
- state, opaque state produced by Init
- resp_msg, the responder's protocol message
- aad, optional associated data, a byte string

Output:
- client_key, a byte string of Nkey bytes
- response, a protocol message for the client to send to the server
- th, transcript hash, a byte string of KDF.Nx bytes
- export_secret, the client's export secret, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

Parameters:
- OQUAKE, parameterized instance of OQUAKE
- PC, password confirmation

def Finish(state, resp_msg, aad):
  (ctx, pw_secret) = state
  (oquake_resp, challenge) = resp_msg

  SK, th = OQUAKE.Finish(ctx, oquake_resp, aad)

  return PC.Respond(SK, th, pw_secret, challenge)
~~~

## Verify {#oquakeplus-verify}

Verify checks the client's password confirmation value and outputs the server's session key and the transcript hash.

~~~
OQUAKE+.Verify

Input:
- state, opaque state produced by Respond
- response, the client's response message, a byte string

Output:
- server_key, a byte string of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

Parameters:
- PC, password confirmation

def Verify(state, response):
  return PC.Verify(state, response)
~~~

# Configurations {#configurations}

This section gives RECOMMENDED configurations for OQUAKE+, in order of preference.
{{test-vectors}} contains a test vector for the first configuration.
An OQUAKE+ configuration extends the corresponding OQUAKE configuration
with the KEM used to carry the confirmation challenge and the KSF used to
derive v and pw_secret at registration. Since both the symmetric PAKE and the transformation use a KDF,
they are distinguished by "PC-" and "PAKE-" prefixes: PC-KDF and
PC-KSF belong to the PAKE-to-aPAKE transformation ({{apake-transform}}), and PAKE-KDF is the KDF of
OQUAKE.
All configurations use the
same ML-KEM parameter set in OQUAKE and for password confirmation.

Identifiers and DSTs follow the rules of {{OQUAKE}}. The identifier of an augmented configuration names the password confirmation KEM after the BUA-sKEM, followed by the KSF and its parameters, e.g., `argon2id-m65536-t3-p4` for Argon2id with m = 65536 KiB, t = 3 passes, and p = 4 lanes, and by the KDF if it is not HKDF-SHA-256.
The DST enters every KDF and KSF input, so it also binds the KSF and its parameters, without sending them.
The OQUAKE+ DST applies throughout, including within OQUAKE.

## Common Parameters {#config-params}

In addition to the common parameters of OQUAKE ({{Section 7.2 of OQUAKE}}), the RECOMMENDED parameters are (see {{params}}):

- Nv = 32
- Nsec = 32

## OQUAKE+ with ML-KEM-1024 {#config-oquakeplus-mlbuaskem1024-mlkem1024}

This is the preferred configuration, since ML-KEM-1024 provides a larger security margin ({{Appendix A.2 of OQUAKE}}).

- Identifier: `oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4`
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: HKDF-SHA-256
- KEM: ML-KEM-1024 {{FIPS203}}, where Nseed = 64, Nct = 1568, and Npk = 1568.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: bba4190ff7865bc8b32e32315b108833dcb6a104adacff28b83648310b718546

## OQUAKE+ with ML-KEM-768 {#config-oquakeplus-mlbuaskem768-mlkem768}

This configuration can be considered when the bandwidth cost would otherwise be too high.

- Identifier: `oquakeplus-mlbuaskem768-mlkem768-argon2id-m65536-t3-p4`
- BUA-sKEM: ML-BUA-sKEM-768
- PAKE-KDF: HKDF-SHA-256
- KEM: ML-KEM-768 {{FIPS203}}, where Nseed = 64, Nct = 1088, and Npk = 1184.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: 9f7009c63de2e20934ac4370c57f7aae3ab20be5cbc6bdc943f6a8bda37e9133

## OQUAKE+ with ML-KEM-1024 and KDF-TurboSHAKE256 {#config-oquakeplus-mlbuaskem1024-mlkem1024-turboshake256}

This configuration is the preferred configuration with KDF-TurboSHAKE256 in place of HKDF-SHA-256 for both KDFs.
It suits implementations that prefer to use only SHA-3-based primitives,
apart from the BLAKE2b used inside Argon2id.

- Identifier: `oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4-turboshake256`
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: KDF-TurboSHAKE256
- KEM: ML-KEM-1024 {{FIPS203}}, where Nseed = 64, Nct = 1568, and Npk = 1568.
- PC-KDF: KDF-TurboSHAKE256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: c4ffabd349016f51920637dde4b80284971855ecacc9ac74410bb20e25c91b01

## Defining New Configurations {#new-configurations}

Other documents can define configurations of OQUAKE+, or of another symmetric PAKE to which the
transformation is applied. The requirements in {{Section 7.6 of OQUAKE}} apply, along with the following:

1. The parameters MUST correspond with the KEM. E.g., Nseed must have the correct length.
2. The identifier MUST name the KSF and the KSF's
   parameters, so that configurations that differ in the parameters of the KSF have different identifiers.
3. A configuration MUST meet the following minimums, which follow from the analysis in {{params}}:
   - The KEM achieves b >= 128 against both classical and quantum attackers, which excludes ML-KEM-512.
   - Nv >= 32 and Nsec >= 32.

# Implementation Considerations

The implementation considerations for OQUAKE ({{Section 8 of OQUAKE}}) apply. In addition, OQUAKE+
has the following explicit error:

- AuthenticationError: Password confirmation fails at the client or server;
  {{pwconf}}

In password confirmation, KEM.Encaps fails only
if the registered public key pk is not a valid public key, which the server can check when it
stores the verifier.

# Security Considerations

The security considerations for OQUAKE ({{Section 9 of OQUAKE}}) also apply to OQUAKE+. This section discusses
those that are specific to augmented PAKEs, i.e., to the transformation in {{apake-transform}}.

OQUAKE+ does not provide hybrid security: its password hiding, like that of OQUAKE, relies on
post-quantum assumptions alone. {{CPACEOQUAKE}} specifies an augmented PAKE with hybrid security.

## Identities {#asymmetric-identities}

In contrast to the symmetric PAKE setting, party identities in the asymmetric
PAKE setting play a different role. The very nature of the asymmetric PAKE
is that one server, with many different registered passwords, can authenticate
many different clients. Consequently, when the protocol runs, the server
needs some way to determine which password registration to use in the protocol.
Beyond ensuring that the server is authenticating the correct client, the
client's identity is what helps the server make this selection.

However, the server identifier carries a similar burden. Indeed,
the server identifier is used to distinguish distinct server instances
from each other so, for example, a client cannot mistakenly authenticate
with server A when communicating with server B. This is especially
important if the client re-uses their identifier across server instances,
since a password registration for server A would then be valid for server B
if the server identity were not incorporated into the protocol.

Based on this, client and server identities are RECOMMENDED for
augmented PAKEs. Both
client and server identities can be long-lived, e.g., a client identity
could be an email address and a server identity could be a domain name.

The identifiers input to GenVerifierMaterial identify the registration. Augmented PAKEs also use them as the U and S of each session, so that applications provide the same (U, S, aad) inputs to symmetric and augmented PAKEs. Information that binds an individual session, e.g., network addresses, can be bound through aad ({{Section 9.4 of OQUAKE}}).

Practically, applications should be mindful of what happens when these
identities change. Since they are both included in the password verifier
(see {{gen-verifiers}}), changing either identifier will require the
verifier to be re-computed and the client to be re-registered. For a single
client, this change is minimal, but for a single server, which can have
many registered clients, this change can be expensive. Applications therefore
ought to consider the longevity and uniqueness of their party identifiers
when instantiating these protocols.

## Export Key {#export-key}

Augmented PAKEs give the client an export secret, from which it derives export keys
with Export(label, context, L) ({{gen-verifiers}}), much like the export key of OPAQUE
{{OPAQUE}}. Export keys allow the client to protect data under its password,
e.g., to encrypt a backup that it stores at the server, without making that data subject to
offline password guessing by anyone who does not hold the verifier. The export secret is fixed
per registration: the client obtains it from GenVerifier at registration and from password
confirmation in every subsequent session, and it changes only when the client registers again.

Export gives each use its own key, separated by its label and context, so applications do not
use one raw key for several purposes. Implementations SHOULD expose Export to applications
rather than export_secret itself.

The export secret is derived from pw_secret and reg_secret ({{gen-verifiers}}). It depends on
pw_secret so that the server, which stores reg_secret, does not learn it: the server would have
to recover pw_secret, which requires an offline guessing attack on the password through the
KSF, as for a compromised verifier ({{verifier-compromise}}). It depends on reg_secret so that
pw_secret alone, e.g., as cached by a client in place of PRS ({{gen-verifiers}}), does not
reveal it, and so that a new registration with the same password and salt yields a new export
key. A network attacker learns reg_secret only by decrypting password confirmation, which
requires the session key SK, and therefore a successful online guess or a break of the
symmetric PAKE, and it would then still need pw_secret. The export secret does not make the
registration record larger, since the KEM key pair is derived from the same reg_secret.

The client MUST NOT use the export secret, or any key exported from it, before it has verified
client_confirm, which is when password confirmation derives it.

[[OPEN ISSUE: Update the proof of the PAKE-to-aPAKE transformation to cover the export secret.]]

## Verifier Compromise {#verifier-compromise}

An attacker that obtains a client's verifier (v, pk, reg_secret) can perform an offline password guessing attack against it, and it can impersonate the server to that client.
This is inherent to augmented PAKEs.
Such an attacker, however, cannot impersonate the client without first recovering the password, which requires pw_secret (or a decapsulation key for this pk).
An attacker that knows v but not both pk and reg_secret can complete the symmetric PAKE, but it cannot pass password confirmation in either role:
computing client_confirm requires encapsulating to the key pair that the client derives, which requires pk and reg_secret, and computing server_confirm requires pw_secret.
Since an attacker that knows v can send the client ciphertexts of its choice, the KEM must be IND-CCA secure ({{deps-kem}}).

## Timing Attacks on Password Confirmation {#timing}

The PAKE-to-aPAKE transformation ({{apake-transform}}) faces a timing issue similar to the one that OQUAKE addresses ({{Section 9.5 of OQUAKE}}).
The client derives its KEM key pair from pw_secret, which is derived from the password, and for the ML-KEM-based KEMs in this document, both key derivation and decapsulation expand a matrix derived from the resulting KEM seed using variable-time rejection sampling.
If the KEM seed depended only on public information and the password, then an attacker that measures this time could perform an offline password guessing attack.
The PAKE-to-aPAKE transformation therefore derives the key pair from pw_secret and reg_secret, a secret random part of the verifier that the server sends to the client.
To ensure that the attacker does not observe reg_secret, it is encrypted with a key derived from the symmetric PAKE's session key ({{pwconf}}).
An attacker that does not hold the verifier does not know reg_secret and cannot relate the timing to a password guess.
Note that an attacker that knows v can make the client use a reg_secret of its choice, but such an attacker can already perform an offline password guessing attack against v.

## Maturity of the Analysis

[[EDITOR'S NOTE: remove in the final version of this document]]

The asymmetric PAKE compilers {{Gu24}} {{LLH24}} that are closely related to the transformation in {{apake-transform}} were
published in 2024, and the security analysis of the transformation {{VJWYMS25}} is similarly new.
The analysis needs to be updated for the export secret ({{export-key}}) and for the password confirmation
in this document ({{params}}).

# IANA Considerations

This document has no IANA actions.

--- back

# Deriving parameters {#params}

This appendix uses the method, conventions, and ML-KEM cost estimates of {{Appendix A of OQUAKE}}. In addition, the following values count the attacker's queries:

- `q_pb`: the number of KSF evaluations.
- `q_KDF`: the number of KDF queries.

In addition to the terms of the symmetric PAKE ({{Appendix A.2 of OQUAKE}}), Theorem 3 of
{{VJWYMS25}} bounds the PAKE-to-aPAKE transformation with the following terms.
Together, these terms require Nv >= 32, Nkc >= 32, and Nx >= 32 for the KDF.

- KEM security: the IND-CCA advantage of the KEM has a factor `q_ses`, which counts positions for a challenge instance, so we tighten this term. The KEM then needs b >= 128. ML-KEM-768 and ML-KEM-1024 achieve this against both classical and quantum attackers. The IND-CCA advantage also covers decryption failures.
- Verifier collisions: `q_pb^2 / 2^(8 * Nv + 1)` requires Nv >= 32. Collision finding does not get a quantum speed-up.
- KSF input collisions: collisions between the KSF inputs computed in GenVerifierMaterial occur with probability `q_KDF^2 / 2^(8 * Nx + 1)`, which requires Nx >= 32. Theorem 3 of {{VJWYMS25}} does not have this term, but we include it because GenVerifierMaterial compresses PRS, U, and S with the KDF before the KSF. As for the verifier, collision finding does not get a quantum speed-up.
- Confirmation value collisions: collisions between confirmation values occur with probability `t^2 / 2^(8 * Nkc)`, which requires Nkc >= 32. Theorem 3 of {{VJWYMS25}} does not have this term, but we include it as for the tag h in OQUAKE.
- Guessing: guessing v or a confirmation value contributes `q_ses / 2^(8 * Nv - 2)` and `q_ses / 2^(8 * Nkc - 2)`, which require Nv >= 16 and Nkc >= 16 to achieve a security level of 128.
- Secret reg_secret: an attacker that does not hold the verifier would have to guess reg_secret to relate the timing of the client's key derivation to a password guess ({{timing}}). This is a search for a target value, so a 32-byte reg_secret achieves a security level of 128 against all attackers.

[[EDITOR'S NOTE: The proof of this bound needs to be updated for the password confirmation in this document, which derives client_confirm from the encapsulated key, and derives the KEM key pair from pw_secret and reg_secret.]]

# Message Encodings {#encodings}

This appendix specifies the byte-level encoding of the messages that OQUAKE+ adds to OQUAKE. The rules in {{Appendix B of OQUAKE}} on
parsing messages, and on specifications that define their own framing, apply to these messages as well. The requirements
on such specifications ({{Appendix C of OQUAKE}}) hold for the fields `enc_c`, `client_confirm`, and `server_confirm` as they do for the fields of OQUAKE.

## Password Confirmation Message Encoding {#pc-encoding}

The password confirmation challenge `(enc_c, client_confirm)`, produced by
PC.Challenge and consumed by PC.Respond ({{pwconf}}), is encoded as:

~~~
challenge = enc_c || client_confirm
~~~

where `enc_c` has `Nct + 32` bytes (the KEM ciphertext length plus the length of reg_secret)
and `client_confirm` has `Nkc` bytes. On receipt, `enc_c = challenge[0 : Nct + 32]` and
`client_confirm = challenge[Nct + 32 :]`. The password confirmation response is the
`server_confirm` value, a byte string of `Nkc` bytes.

## OQUAKE+ Message Encoding

The OQUAKE+ initiator message is an OQUAKE initiator message.

The OQUAKE+ responder message `(oquake_resp, challenge)`, produced by
OQUAKE+.Respond and consumed by OQUAKE+.Finish ({{oquakeplus}}), is encoded
as:

~~~
resp_msg = oquake_resp || challenge
~~~

where `oquake_resp` is an OQUAKE responder message of `BUA-sKEM.Nct + Nkc` bytes
and `challenge` is a password confirmation challenge. On receipt,
`oquake_resp = resp_msg[0 : BUA-sKEM.Nct + Nkc]` and
`challenge = resp_msg[BUA-sKEM.Nct + Nkc :]`.

The OQUAKE+ response message is a password confirmation response.

## Registration Message Encoding {#registration-message-encoding}

The registration message described in {{apake-transform}}, carrying the client's salt,
verifier (v, pk, reg_secret), and identifiers, is encoded as:

~~~
reg_msg = salt || v || pk || reg_secret ||
          lv_encode(U) || lv_encode(S)
~~~

where `salt` has 32 bytes, `v` has `Nv` bytes, `pk` has `KEM.Npk` bytes, and `reg_secret`
has 32 bytes. On receipt, the fields are recovered as `salt = reg_msg[0 : 32]`,
`v = reg_msg[32 : 32 + Nv]`,
`pk = reg_msg[32 + Nv : 32 + Nv + KEM.Npk]`,
`reg_secret = reg_msg[32 + Nv + KEM.Npk : 64 + Nv + KEM.Npk]`, and the identifiers by
successive `lv_decode` calls over the remainder.

# Test Vectors {#test-vectors}

This section contains a test vector for the first configuration in {{configurations}}.
In addition to the labels defined in {{Appendix D of OQUAKE}}, it uses the following labels for randomness:

- reg_secret: the value sampled in GenVerifier
- kem_encaps_m: the randomness m of KEM.Encaps in PC.Challenge

It uses the following labels for intermediate values:

- ksf_input, v, pw_secret, and pk: the values in GenVerifierMaterial and GenVerifier
- pc_k: the KEM shared secret in password confirmation

It also lists the export secret export_secret, and the 32-byte output, listed as export, of Export with the inputs export_label and export_context.
The message reg_msg is the registration message ({{registration-message-encoding}}).

This test vector uses the configuration `oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4`.

{::include poc/vectors/oquakeplus-mlbuaskem1024-mlkem1024-argon2id-m65536-t3-p4.md}
