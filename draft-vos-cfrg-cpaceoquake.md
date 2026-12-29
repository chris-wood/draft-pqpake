---
title: "CPaceOQUAKE and CPaceOQUAKE+: Hybrid Post-Quantum Password-Authenticated Key Exchange"
abbrev: "CPaceOQUAKE"
category: info

docname: draft-vos-cfrg-cpaceoquake-latest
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

informative:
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
  HR24:
    title: "PAKE Combiners and Efficient Post-Quantum Instantiations"
    target: https://eprint.iacr.org/2024/1621
    author:
      -
        name: Julia Hesse
      -
        name: Michael Rosenberg
  LL24:
    title: "Hybrid Password Authentication Key Exchange in the UC Framework"
    target: https://eprint.iacr.org/2024/1630
    author:
      -
        name: You Lyu
      -
        name: Shengli Liu
  GRSV25:
    title: "Hybrid Obfuscated Key Exchange and KEMs"
    target: https://eprint.iacr.org/2025/408
    author:
      -
        name: Felix Günther
      -
        name: Michael Rosenberg
      -
        name: Douglas Stebila
      -
        name: Shannon Veitch
  ES21:
    title: "The 'quantum annoying' property of password-authenticated key exchange protocols"
    target: https://eprint.iacr.org/2021/696
    author:
      -
        name: Edward Eaton
      -
        name: Douglas Stebila
  AHH21:
    title: "Security Analysis of CPace"
    target: https://eprint.iacr.org/2021/114
    author:
      -
        name: Michel Abdalla
      -
        name: Björn Haase
      -
        name: Julia Hesse


--- abstract

This document specifies two hybrid password-authenticated key exchange (PAKE) protocols, which
remain secure as long as either their classical or their post-quantum component is secure.
CPaceOQUAKE is a symmetric PAKE that runs the classical PAKE CPace and the post-quantum PAKE OQUAKE
sequentially. CPaceOQUAKE+ is its augmented version for client-server settings, obtained by applying to
CPaceOQUAKE the transformation that turns OQUAKE into OQUAKE+. This document also provides
recommended configurations for both protocols.

--- middle

# Introduction

OQUAKE {{OQUAKE}} and OQUAKE+ {{OQUAKE-PLUS}} are post-quantum PAKEs. Depending on the threat model, transitioning to a pure, post-quantum
PAKE may not be desirable. Post-quantum PAKEs are new, meaning that both their design and
implementations are new. In practice, hedging against failures in either is done
with hybrid designs, wherein a classical and post-quantum variant are combined such
that the overall protocol remains secure so long as either assumption underlying the
two variants, or their implementations, is secure. This protects against vulnerabilities
in either the classical or post-quantum components. However, unlike traditional
key exchange algorithms, combining PAKEs is not straightforward;
see {{VJWYMS25}} for more details.

This document specifies two hybrid PAKEs:

1. CPaceOQUAKE ({{CPaceOQUAKE}}), a hybrid symmetric PAKE, which runs the classical PAKE CPace {{!CPACE=I-D.irtf-cfrg-cpace}} and OQUAKE sequentially; and
2. CPaceOQUAKE+ ({{CPaceOQUAKEplus}}), its augmented version, which applies the PAKE-to-aPAKE transformation of {{OQUAKE-PLUS}} to CPaceOQUAKE.

CPaceOQUAKE+ is the protocol intended for the common client-server deployment. {{Section 2 of OQUAKE}} describes the
deployments that motivate each protocol, and
{{configurations}} provides recommended configurations for each.

This document specifies only how these components are combined. An implementer of CPaceOQUAKE also needs {{OQUAKE}} and {{CPACE}},
and an implementer of CPaceOQUAKE+ also needs {{OQUAKE-PLUS}}; {{from-others}} lists what is taken from each.

# Conventions and Definitions

{::boilerplate bcp14-tagged}

## Definitions from OQUAKE and OQUAKE+ {#from-others}

This document uses the definitions that {{Section 2.1 of OQUAKE-PLUS}} lists, from {{OQUAKE}}, and the following definitions from {{OQUAKE-PLUS}}, without repeating them.

| Definition | Specified in |
|---|---|
| KEM with DeriveKeyPair and Nseed | {{Section 3.1 of OQUAKE-PLUS}} |
| KSF: Stretch, and Argon2id | {{Section 3.2 of OQUAKE-PLUS}} |
| PAKE-to-aPAKE transformation, and the verifier (v, pk, reg_secret) | {{Section 4 of OQUAKE-PLUS}} |
| GenVerifierMaterial, GenVerifier, Export, and client registration | {{Section 4.1 of OQUAKE-PLUS}} |
| PC.Challenge, PC.Respond, and PC.Verify | {{Section 4.2 of OQUAKE-PLUS}} |
| Password confirmation and registration message encodings | {{Appendix B of OQUAKE-PLUS}} |
{: #tab-from-oquake-plus title="Definitions from OQUAKE+"}

CPace is used through the functions CPace.Init, CPace.Respond, and CPace.Finish, which {{cpace}} defines in terms of {{CPACE}}.

# Hybrid KEMs {#hybrid-kems}

CPaceOQUAKE+ uses a hybrid KEM for password confirmation. The configurations
in this document ({{configurations}}) use X-Wing {{!XWING=I-D.connolly-cfrg-xwing-kem}} and MLKEM1024-P384
{{!CONCRETE-HYBRID-KEMS=I-D.irtf-cfrg-concrete-hybrid-kems}}.
For these KEMs, DeriveKeyPair uses the seed directly, as specified in {{CONCRETE-HYBRID-KEMS}}:
for X-Wing, it is
`GenerateKeyPairDerand(seed)` {{XWING}}. Implementations MUST NOT use the HPKE-style
`DeriveKeyPair(ikm)` of {{XWING}} instead, which first hashes its input and therefore derives a
different key pair.

# Hybrid PAKE: CPaceOQUAKE {#CPaceOQUAKE}

This section specifies the hybrid PAKE called CPaceOQUAKE.
It is built on a sequential combiner that takes two PAKEs, denoted Stage 1 and Stage 2, that both implement the common interface of {{OQUAKE}}, and composes them into one hybrid PAKE.
This combiner is based on the `Sequential PAKE Combiner' protocol proposed by {{HR24}}.
A close variant was also analyzed in {{LL24}}.
CPaceOQUAKE is the instantiation of this combiner with CPace ({{cpace}}) as Stage 1 and OQUAKE as Stage 2, which assumes that OQUAKE is instantiated with a quantum-resistant BUA-sKEM.
The augmented version, CPaceOQUAKE+, is specified in {{CPaceOQUAKEplus}}.

Whereas running these two PAKEs in parallel realizes a worst-of-both worlds PAKE, this sequential composition realizes a combined PAKE that remains as secure as the strongest of its two component PAKEs.
In other words, it resists attacks that break either sub-PAKE.
For example, it remains secure either if a quantum-capable attacker breaks CPace or if there is a flaw in the implementation of OQUAKE.
The reason a parallel combination of CPace and OQUAKE does not achieve best-of-both-worlds security is that it requires both underlying PAKEs to hide the password unconditionally.
For more information, see {{hybrid-design}}.

The sequential combiner overcomes this limitation: it only requires Stage 1's PAKE to unconditionally hide the password.
The combiner first runs Stage 1, establishing session key SK1 and transcript hash th1, and then runs Stage 2 with secret_context=SK1 and public_context=EncodePublicContext(prev_th=th1).
Stage 2 derives an effective password from (PRS, th1, SK1) and uses it throughout.
The final session key is derived from Stage 2's session key, SK1, and Stage 2's transcript hash, which covers both stages.
See the diagram below.

~~~ aasvg
            Client                 Server
              |                      |
              |     +---------+      |
              |     | Stage 1 |      |
     PRS ---->+---->|  PAKE   |<-----+<---- PRS
              |     +---------+      |
              |          |           |
              |       SK1, th1       |
              |          |           |
              |     +---------+      |
              |     | Stage 2 |      |
     PRS ---->+---->|  PAKE   |<-----+<---- PRS
                    +---------+
                      |      |
                      |      |
  client_key, th <----+      +----> server_key, th
~~~

We note that this document only specifies the composition above with CPace and OQUAKE.
It is not necessarily true that one can securely compose all PAKEs this way.

At a high level, CPaceOQUAKE is a three-message protocol that runs between client and server wherein, upon completion, both parties share the same session key if they agree on the password-related string (PRS), the public_context, and aad.
Otherwise, they obtain random session keys.

The client initiates CPace.
Upon receiving the client's first message, the server finishes CPace and uses its SK1 to initiate OQUAKE.
The server sends its CPace response along with its first OQUAKE message.
After that, the client finishes CPace and responds to OQUAKE.

CPaceOQUAKE does not take a session identifier.
Stage 2's public_context binds CPace's transcript hash th1 as prev_th, which covers the public_context and the messages Ya and Yb.
Since each party contributes a fresh Ya or Yb, th1 is unique to the session.
The aad is bound only in Stage 2, through OQUAKE's key and tag h: the client inputs it when it finishes CPace and responds to OQUAKE, and the server when it finishes OQUAKE.

See the diagram below for an overview of the protocol flow.
There are four functions: Init and InitiatorFinish are intended to be called by the client, and Respond and ResponderFinish are intended to be called by the server.
The byte-level encoding of the protocol messages is specified in {{encodings}}.

~~~aasvg
Client: PRS,pub_ctx,aad             Server: PRS,pub_ctx,aad
        -----------------------------------------
     ctx, msg1 =                           |
CPaceOQUAKE.Init(PRS,pub_ctx)              |
             |                             |
             |           msg1              |
             |---------------------------->|
             |                             |
             |                  ctx, msg2 =
             |       CPaceOQUAKE.Respond(PRS,pub_ctx,msg1)
             |                             |
             |           msg2              |
             |<----------------------------|
             |                             |
     client_key, msg3, th =                |
CPaceOQUAKE.InitiatorFinish(               |
  PRS,pub_ctx,ctx,msg2,aad)                |
             |                             |
             |           msg3              |
             |---------------------------->|
             |                             |
             |              server_key, th =
             |   CPaceOQUAKE.ResponderFinish(ctx,msg3,aad)
             |                             |
        -----------------------------------------
     output client_key, th          output server_key, th
~~~

## Client Initiation

The client initiates CPace (Stage 1).

~~~
CPaceOQUAKE.Init

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string

Output:
- state, opaque state for the initiator to store
- msg, a protocol message for the initiator to send to the responder

Parameters:
- CPace, parameterized instance of CPace

def Init(PRS, public_context):
  ctx1, Ya = CPace.Init(PRS, public_context)
  return ctx1, Ya
~~~

## Server Response

The server finishes CPace and initiates OQUAKE (Stage 2), using the CPace session key as OQUAKE's
secret_context and the CPace transcript hash as prev_th in OQUAKE's public_context.
The server MUST abort if its received message does not have the correct length.

~~~
CPaceOQUAKE.Respond

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string
- init_msg, the message received from the client

Output:
- state, opaque state for the responder to store
- msg, a protocol message for the responder to send to the initiator

Parameters:
- CPace, parameterized instance of CPace
- OQUAKE, parameterized instance of OQUAKE

def Respond(PRS, public_context, init_msg):
  Ya = init_msg

  key1, Yb, th1 = CPace.Respond(PRS, public_context, Ya)
  public_context2 = EncodePublicContext(prev_th=th1)
  ctx2, oquake_init = OQUAKE.Init(PRS, public_context2, key1)

  resp_msg = (Yb, oquake_init)

  return State(ctx2, key1), resp_msg
~~~

## Client Finish

The client finishes CPace and responds to OQUAKE.
It derives the session key from OQUAKE's session key, the CPace session key, and OQUAKE's transcript hash,
which is also the CPaceOQUAKE transcript hash.
The client MUST abort if its received message does not have the correct length.

~~~
CPaceOQUAKE.InitiatorFinish

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string
- state, the state generated by CPaceOQUAKE.Init
- resp_msg, the message received from the server
- aad, optional associated data, a byte string

Output:
- key, a shared secret of Nkey bytes
- msg, a protocol message for the initiator to send to the responder
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- CPace, parameterized instance of CPace
- OQUAKE, parameterized instance of OQUAKE
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def InitiatorFinish(PRS, public_context, state, resp_msg, aad):
  ctx1 = state
  (Yb, oquake_init) = resp_msg

  key1, th1 = CPace.Finish(ctx1, public_context, Yb)
  public_context2 = EncodePublicContext(prev_th=th1)
  msg, key2, th2 = OQUAKE.Respond(PRS, public_context2, key1, aad,
                                  oquake_init)

  prk = KDF.Extract(key2, DST || "CPaceOQUAKE" || th2 || key1)
  client_key = KDF.Expand(prk, DST || "key", Nkey)

  return client_key, msg, th2
~~~

## Server Finish

The server finishes OQUAKE and derives the session key in the same way as the client.
The server MUST abort if its received message does not have the correct length.

~~~
CPaceOQUAKE.ResponderFinish

Input:
- state, the state generated by CPaceOQUAKE.Respond
- msg3, the message received from the client
- aad, optional associated data, a byte string

Output:
- key, a shared secret of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- OQUAKE, parameterized instance of OQUAKE
- KDF, a KDF instance
- DST, domain separation tag, a byte string

def ResponderFinish(state, msg3, aad):
  (ctx2, key1) = state
  key2, th2 = OQUAKE.Finish(ctx2, msg3, aad)

  prk = KDF.Extract(key2, DST || "CPaceOQUAKE" || th2 || key1)
  server_key = KDF.Expand(prk, DST || "key", Nkey)

  return server_key, th2
~~~

# Augmented Hybrid PAKE: CPaceOQUAKE+ {#CPaceOQUAKEplus}

CPaceOQUAKE+ is the hybrid aPAKE obtained by applying the transformation of {{Section 4 of OQUAKE-PLUS}} to CPaceOQUAKE ({{CPaceOQUAKE}}).
It is a five-message aPAKE designed to provide security against both classical and quantum-capable attackers ({{quantum-attackers}}).
The first three messages are entirely CPaceOQUAKE, while the last two messages are the password confirmation protocol.
To ensure hybrid post-quantum security, the KEM used during password confirmation must be a hybrid KEM.

Upon successful completion of the entire protocol, the client and server will share a
symmetric key that was authenticated by knowledge of the password. The protocol
aborts if the password did not match.

Clients register as specified in {{Section 4.1 of OQUAKE-PLUS}}. A complete protocol flow is shown below. The client needs the salt before the
protocol starts.

~~~aasvg
Client: PRS,salt,U,S,aad               Server: v,pk,reg_secret,
                                               U,S,aad
          ----------------------------------------
ctx, msg1 = CPaceOQUAKE+.Init(                 |
  PRS,salt,U,S)                                |
            |               msg1               |
            |--------------------------------->|
            |                                  |
            |                ctx, msg2 = CPaceOQUAKE+.Respond(
            |                   v,U,S,msg1)
            |                                  |
            |               msg2               |
            |<---------------------------------|
            |                                  |
  ctx, msg3 = CPaceOQUAKE+.InitiatorContinue(  |
     ctx,msg2,aad)                             |
            |               msg3               |
            |--------------------------------->|
            |                                  |
            |       ctx, msg4 = CPaceOQUAKE+.ResponderContinue(
            |         ctx,msg3,aad,pk,reg_secret)
            |                                  |
            |               msg4               |
            |<---------------------------------|
            |                                  |
  client_key, msg5, th, export_secret =        |
     CPaceOQUAKE+.InitiatorFinish(
     ctx,msg4)                                 |
            |               msg5               |
            |--------------------------------->|
            |                                  |
            |  server_key, th = CPaceOQUAKE+.ResponderFinish(ctx,msg5)
            |                                  |
          ----------------------------------------
      output client_key, th             output server_key, th
~~~

The protocol has six functions. Init, InitiatorContinue, and InitiatorFinish are
intended to be called by the client, and Respond, ResponderContinue, and
ResponderFinish are intended to be called by the server. The byte-level encoding
of the protocol messages is specified in {{encodings}}.

## Client Initiation {#plus-client-initiation}

Init derives the verifier material from the client's password
and initiates CPaceOQUAKE with the verifier's v instead of PRS.
The client and server identifiers used at registration also make up the public_context.

~~~
CPaceOQUAKE+.Init

Input:
- PRS, password-related string, a byte string
- salt, client-specific salt, a byte string
- U and S, client and server identifiers used at registration

Output:
- state, opaque state for the initiator to store
- msg, a protocol message for the initiator to send to the responder

Parameters:
- CPaceOQUAKE, parameterized instance of CPaceOQUAKE

def Init(PRS, salt, U, S):
  (v, pw_secret) = GenVerifierMaterial(PRS, salt, U, S)
  public_context = EncodePublicContext(U, S)
  ctx, msg = CPaceOQUAKE.Init(v, public_context)
  return State(ctx, v, pw_secret, public_context), msg
~~~

## Server Response {#plus-server-response}

Respond responds to CPaceOQUAKE using the verifier's v instead of PRS.

~~~
CPaceOQUAKE+.Respond

Input:
- v, part of the client's registered verifier, a byte string of Nv bytes
- U and S, client and server identifiers used at registration
- init_msg, the message received from the client

Output:
- state, opaque state for the responder to store
- msg, a protocol message for the responder to send to the initiator

Parameters:
- CPaceOQUAKE, parameterized instance of CPaceOQUAKE

def Respond(v, U, S, init_msg):
  public_context = EncodePublicContext(U, S)
  ctx, msg = CPaceOQUAKE.Respond(v, public_context, init_msg)
  return ctx, msg
~~~

## Client Continue {#plus-client-continue}

InitiatorContinue completes CPaceOQUAKE.
The client retains the resulting key SK and transcript hash th for password confirmation.
SK MUST NOT be used as a session key.

~~~
CPaceOQUAKE+.InitiatorContinue

Input:
- state, the state generated by CPaceOQUAKE+.Init
- msg2, the message received from the server
- aad, optional associated data, a byte string

Output:
- state, opaque state for the initiator to store
- msg, a protocol message for the initiator to send to the responder

Parameters:
- CPaceOQUAKE, parameterized instance of CPaceOQUAKE

def InitiatorContinue(state, msg2, aad):
  (ctx, v, pw_secret, public_context) = state
  SK, msg, th = CPaceOQUAKE.InitiatorFinish(v, public_context, ctx, msg2,
                                            aad)
  return State(SK, th, pw_secret), msg
~~~

## Server Continue {#plus-server-continue}

ResponderContinue completes CPaceOQUAKE and challenges the client to confirm its password.
The server_key held in the returned state MUST NOT be used before ResponderFinish succeeds.

~~~
CPaceOQUAKE+.ResponderContinue

Input:
- state, the state generated by CPaceOQUAKE+.Respond
- msg3, the message received from the client
- aad, optional associated data, a byte string
- pk, part of the client's registered verifier, a KEM public key
- reg_secret, part of the client's registered verifier, a byte string of 32 bytes

Output:
- state, opaque state for the responder to store
- msg, a protocol message for the responder to send to the initiator

Parameters:
- CPaceOQUAKE, parameterized instance of CPaceOQUAKE
- PC, password confirmation

def ResponderContinue(state, msg3, aad, pk, reg_secret):
  SK, th = CPaceOQUAKE.ResponderFinish(state, msg3, aad)
  return PC.Challenge(SK, th, pk, reg_secret)
~~~

## Client Finish {#plus-client-finish}

The client responds to the password confirmation challenge, obtaining the CPaceOQUAKE+ session key, the confirmation value it sends to the server, and the transcript hash.
The client aborts if the server's password confirmation value does not verify.

~~~
CPaceOQUAKE+.InitiatorFinish

Input:
- state, the state generated by CPaceOQUAKE+.InitiatorContinue
- msg4, the message received from the server

Output:
- client_key, a shared secret of Nkey bytes
- msg, a protocol message for the initiator to send to the responder
- th, transcript hash, a byte string of KDF.Nx bytes
- export_secret, the client's export secret, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

Parameters:
- PC, password confirmation

def InitiatorFinish(state, msg4):
  (SK, th, pw_secret) = state
  return PC.Respond(SK, th, pw_secret, msg4)
~~~

## Server Finish {#plus-server-finish}

The server finishes the protocol by verifying the client's password confirmation value, and outputs the session key and the transcript hash.

~~~
CPaceOQUAKE+.ResponderFinish

Input:
- state, the state generated by CPaceOQUAKE+.ResponderContinue
- msg5, the message received from the client

Output:
- server_key, a shared secret of Nkey bytes
- th, transcript hash, a byte string of KDF.Nx bytes

Exceptions:
- AuthenticationError, raised when the password confirmation values do not match

Parameters:
- PC, password confirmation

def ResponderFinish(state, msg5):
  return PC.Verify(state, msg5)
~~~

# Configurations {#configurations}

This section gives RECOMMENDED configurations for both protocols, in order of preference.
{{test-vectors}} contains test vectors for the first configuration of each protocol.
Identifiers and DSTs follow the rules of {{OQUAKE}} and {{OQUAKE-PLUS}}, with the CPace group named after the protocol name.

The configurations are nested in the same way as the protocols themselves.
Each names only the components the protocol uses, and a protocol that builds on another inherits that protocol's entries.
As a result, each CPaceOQUAKE+ configuration combines the entries of the corresponding CPaceOQUAKE and OQUAKE+ configurations, with a hybrid KEM in place of ML-KEM as the password confirmation KEM.
The common parameters of OQUAKE ({{Section 7.2 of OQUAKE}}) and, for CPaceOQUAKE+, of OQUAKE+ ({{Section 6.1 of OQUAKE-PLUS}}) apply.
The DST of the outermost configuration applies throughout: an
implementation of CPaceOQUAKE+ uses the CPaceOQUAKE+ DST for CPace, OQUAKE, and
password confirmation alike.

The preferred configurations use ML-KEM-1024 in OQUAKE, which provides a larger security margin ({{Appendix A.2 of OQUAKE}}), and X25519 in CPace, CPace's primary recommended suite.

## CPaceOQUAKE {#config-cpaceoquake}

A CPaceOQUAKE configuration extends the corresponding OQUAKE configuration with the CPace group and hash.
Its KDF is listed as PAKE-KDF, to distinguish it from the PC-KDF that CPaceOQUAKE+ uses for the PAKE-to-aPAKE transformation.
The first two configurations use CPace's primary recommended suite.
The third uses P-384, the curve of the hybrid KEM in the corresponding CPaceOQUAKE+ configuration.

### CPaceOQUAKE with X25519 and ML-KEM-1024 {#config-cpaceoquake-x25519-mlbuaskem1024}

This is the preferred configuration.
This corresponds to the `oquake-mlbuaskem1024` configuration.

- Identifier: `cpaceoquake-x25519-mlbuaskem1024`
- CPace-Group: CPACE-X25519-SHA512 {{Section 5 of CPACE}}
- CPace-Hash: SHA-512
- Ny: 32
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: HKDF-SHA-256
- DST: 4376e45164b77d12ea4d1a2e0ec94cbffea3c7ee185d98bb27c895dbfb90dab9

### CPaceOQUAKE with X25519 and ML-KEM-768 {#config-cpaceoquake-x25519-mlbuaskem768}

This configuration can be considered when the bandwidth cost would otherwise be too high.
This corresponds to the `oquake-mlbuaskem768` configuration.

- Identifier: `cpaceoquake-x25519-mlbuaskem768`
- CPace-Group: CPACE-X25519-SHA512 {{Section 5 of CPACE}}
- CPace-Hash: SHA-512
- Ny: 32
- BUA-sKEM: ML-BUA-sKEM-768
- PAKE-KDF: HKDF-SHA-256
- DST: 10a563e8c87297f91b4664718b1e30dc5ecd6c7a666e0e38458def0bc9cec29e

### CPaceOQUAKE with P-384 and ML-KEM-1024 {#config-cpaceoquake-p384-mlbuaskem1024}

This configuration uses P-384, the curve of the hybrid KEM in `cpaceoquakeplus-p384-mlbuaskem1024-mlkem1024p384-argon2id-m65536-t3-p4`.
This corresponds to the `oquake-mlbuaskem1024` configuration.

- Identifier: `cpaceoquake-p384-mlbuaskem1024`
- CPace-Group: CPACE-P384_XMD:SHA-384_SSWU_NU_-SHA384 {{Section 5 of CPACE}}
- CPace-Hash: SHA-384
- Ny: 97
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: HKDF-SHA-256
- DST: 8a1b85904fd7790c24a31c7004fa04696dcc80e90697c9ead9a1263469bbcc59

## CPaceOQUAKE+ {#config-cpaceoquakeplus}

Since CPaceOQUAKE+ targets hybrid security, its password confirmation KEM is a hybrid KEM ({{hybrid-kems}}).

### CPaceOQUAKE+ with X25519, ML-KEM-1024, and X-Wing {#config-cpaceoquakeplus-x25519-mlbuaskem1024-xwing}

This is the preferred configuration.
This corresponds to the `cpaceoquake-x25519-mlbuaskem1024` configuration.
Note that it requires both ML-KEM-1024 and ML-KEM-768.
The latter is used by X-Wing.

- Identifier: `cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4`
- CPace-Group: CPACE-X25519-SHA512 {{Section 5 of CPACE}}
- CPace-Hash: SHA-512
- Ny: 32
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: HKDF-SHA-256
- KEM: X-Wing {{XWING}}, where Nseed = 32, Nct = 1120, and Npk = 1216.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: 2aa1c3986d21ba7e5097438f68e5cb3e0d3ad93dc957b87bef4b487399fee2ff

### CPaceOQUAKE+ with P-384, ML-KEM-1024, and MLKEM1024-P384 {#config-cpaceoquakeplus-p384-mlbuaskem1024-mlkem1024p384}

This configuration can be considered when a single ML-KEM parameter set and a single curve are preferred: it uses ML-KEM-1024 and P-384 throughout.
This corresponds to the `cpaceoquake-p384-mlbuaskem1024` configuration.

- Identifier: `cpaceoquakeplus-p384-mlbuaskem1024-mlkem1024p384-argon2id-m65536-t3-p4`
- CPace-Group: CPACE-P384_XMD:SHA-384_SSWU_NU_-SHA384 {{Section 5 of CPACE}}
- CPace-Hash: SHA-384
- Ny: 97
- BUA-sKEM: ML-BUA-sKEM-1024
- PAKE-KDF: HKDF-SHA-256
- KEM: MLKEM1024-P384 {{CONCRETE-HYBRID-KEMS}}, where Nseed = 32, Nct = 1665, and Npk = 1665.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: 927274a9f89818ca88f5d68793c88344989218e848d15a46f947c3666b252e1c

### CPaceOQUAKE+ with X25519, ML-KEM-768, and X-Wing {#config-cpaceoquakeplus-x25519-mlbuaskem768-xwing}

This configuration can be considered when the bandwidth cost would otherwise be too high.
This corresponds to the `cpaceoquake-x25519-mlbuaskem768` configuration.

- Identifier: `cpaceoquakeplus-x25519-mlbuaskem768-xwing-argon2id-m65536-t3-p4`
- CPace-Group: CPACE-X25519-SHA512 {{Section 5 of CPACE}}
- CPace-Hash: SHA-512
- Ny: 32
- BUA-sKEM: ML-BUA-sKEM-768
- PAKE-KDF: HKDF-SHA-256
- KEM: X-Wing {{XWING}}, where Nseed = 32, Nct = 1120, and Npk = 1216.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: 90df917f00ba1fd72784641c45917f8cbbe11429191b29f278add3443943f2f9

## Defining New Configurations

Other documents can define configurations of CPaceOQUAKE and CPaceOQUAKE+. The requirements in {{Section 7.6 of OQUAKE}} and, for CPaceOQUAKE+, in {{Section 6.5 of OQUAKE-PLUS}} apply, along with the following:

1. When targeting hybrid security, KEM MUST be a hybrid KEM, i.e., one that achieves both classical and post-quantum security.
2. The CPace hash MUST produce at least 32 bytes ({{params-cpaceoquake}}).

It is RECOMMENDED that a configuration of CPaceOQUAKE+ use the same curve in CPace and in the hybrid password confirmation KEM.
Using the same ML-KEM parameter set in OQUAKE and in the password confirmation KEM further reduces code size.

For instance, one possible additional configuration for CPaceOQUAKE+ uses P-256 throughout:

- Identifier: `cpaceoquakeplus-p256-mlbuaskem768-mlkem768p256-argon2id-m65536-t3-p4`
- CPace-Group: CPACE-P256_XMD:SHA-256_SSWU_NU_-SHA256 {{Section 5 of CPACE}}
- CPace-Hash: SHA-256
- Ny: 65
- BUA-sKEM: ML-BUA-sKEM-768
- PAKE-KDF: HKDF-SHA-256
- KEM: MLKEM768-P256 {{CONCRETE-HYBRID-KEMS}}, where Nseed = 32, Nct = 1153, and Npk = 1249.
- PC-KDF: HKDF-SHA-256
- PC-KSF: Argon2id(m = 65536, t = 3, p = 4)
- DST: b0149c512b7795c114f6bbacbc4a54007aaef8428fa2e21b0bfc63d5215c1669

# Implementation Considerations

The implementation considerations for OQUAKE ({{Section 8 of OQUAKE}}) and, for CPaceOQUAKE+, for OQUAKE+ ({{Section 7 of OQUAKE-PLUS}}) apply. In addition, both protocols
have the following explicit error:

- CPaceError: An invalid value, such as a point that yields the group identity,
  was encountered in the CPace stage; {{cpace}}

# Security Considerations

The security considerations for OQUAKE ({{Section 9 of OQUAKE}}) apply to both protocols, and those for augmented PAKEs ({{Section 8 of OQUAKE-PLUS}}) apply to CPaceOQUAKE+, apart from those that concern the lack of hybrid security. This section discusses
those that are specific to hybrid PAKEs.

## Hybrid Design {#hybrid-design}

CPaceOQUAKE and CPaceOQUAKE+ are hybrid PAKE protocols, meaning that the overall
protocol remains secure so long as either the classical assumptions underlying
CPace, i.e., the gap Diffie-Hellman assumption, or the post-quantum assumptions,
i.e., D-MLWE used by OQUAKE, hold. This protects against vulnerabilities in
either the classical or post-quantum components.

Moreover, OQUAKE does not unconditionally hide the password, so an attacker that breaks the D-MLWE assumption can mount an offline
dictionary attack against an OQUAKE transcript ({{Section 9.2 of OQUAKE}}).
The sequential composition described in
{{CPaceOQUAKE}} is what prevents this from applying to the original PRS here,
since OQUAKE receives an effective password derived from (PRS, SK1) rather than
PRS itself. CPace, in contrast, is unconditionally password hiding.
This property is what makes CPace safe to use as the first stage of a sequential combiner: its
output key is never subjected to a verification check on its own, so an attacker who breaks the
Diffie-Hellman assumption learns nothing from the CPace messages alone.

This is precisely why the sequential hybrid composition specified in this document is valuable:
an attacker must break both a classical and a post-quantum hard problem simultaneously to
retroactively recover the password protected by CPaceOQUAKE(+), a strictly stronger guarantee than
any single-primitive PAKE, classical or post-quantum alone, can offer.

The benefits of this hybrid protection come at the cost of protocol and round
complexity. From a protocol perspective, beyond two independent PAKEs treated
nearly as black boxes, additional protocol logic is needed to combine the PAKEs
together and produce a shared secret based on both PAKEs. From a round
perspective, the hybrid PAKE introduces additional round trips, complicating
integration into higher-level protocols like TLS. Finally, the hybrid protocol
is comparatively new and has not yet received significant peer review
(compared to the non-hybrid PAKEs). However, the core sequential-composition
design has been independently analyzed by at least three different groups,
improving overall confidence in the design.

## Security Against Quantum Attackers {#quantum-attackers}

CPace is only quantum-annoying {{ES21}}: a quantum attacker must solve a discrete logarithm per password guess.
The security of CPaceOQUAKE and CPaceOQUAKE+ against quantum attackers therefore relies on that of OQUAKE ({{Section 9.1 of OQUAKE}}).

## Maturity of the Analysis

[[EDITOR'S NOTE: remove in the final version of this document]]

The PAKE combiners used to hybridize OQUAKE with
CPace {{HR24}}{{LL24}} were
published in 2024. {{GRSV25}} takes a different approach, constructing a hybrid PAKE
from a combiner of obfuscated KEMs; this relies on a non-standard KEM with larger public keys and
ciphertexts. The security analysis backing this document's specific composition
{{VJWYMS25}} is similarly new.
The open issues in {{OQUAKE}} and {{OQUAKE-PLUS}} also concern the protocols in this document.

# IANA Considerations

This document has no IANA actions.

--- back

# Deriving parameters {#params}

This appendix uses the method and conventions of {{Appendix A of OQUAKE}}. In addition, `q_H` counts the attacker's queries to the random oracle in the bounds for CPaceOQUAKE ({{params-cpaceoquake}}).

## Parameters for CPace {#params-cpace}

{{AHH21}} bounds CPace by `l^2 / p + 2 * l^2 * Adv_sSDH + Adv_sCDH`, where l is the number of queries to the hash-to-curve function and p is the group order. Since the factor `l^2` counts positions for a challenge instance and the Diffie-Hellman problem is random self-reducible, we tighten this term. Generic Diffie-Hellman attacks have an advantage of approximately `t^2 / p`, so CPace reaches λ of approximately log2(p)/2, which is roughly 126 for X25519, 128 for P-256, and 192 for P-384.

## Parameters for CPaceOQUAKE {#params-cpaceoquake}

{{VJWYMS25}} gives two bounds, following {{HR24}}: one if CPace is secure, and the other if OQUAKE is secure. Against classical attackers, CPaceOQUAKE reaches the higher of the levels of CPace and OQUAKE, and against quantum attackers it reaches the level of OQUAKE.

Besides the advantage against CPace or OQUAKE, each bound has terms of order `q_H / 2^(8 * n)`, where n is the length of CPace's session key, of effective_PRS, or of the session key. These terms describe guessing a key, so against quantum attackers they become `t^2 / 2^(8 * n)`. To achieve a security level of 128, these keys must be at least 32 bytes, so Nkey >= 32, and we require a CPace hash output of at least 32 bytes.

## Parameters for CPaceOQUAKE+ {#params-cpaceoquakeplus}

CPaceOQUAKE+ applies the PAKE-to-aPAKE transformation to CPaceOQUAKE, so its requirements are those described both in {{params-cpaceoquake}} and {{Appendix A of OQUAKE-PLUS}}. The hybrid KEMs X-Wing and MLKEM768-P256 (which use ML-KEM-768) and MLKEM1024-P384 (which uses ML-KEM-1024) achieve the required b >= 128 against both classical and quantum attackers.

# CPace Wrapper {#cpace}

CPace is a classical elliptic curve-based PAKE {{CPACE}}. This appendix wraps the CPace specification in a consistent interface, following the common PAKE interface of {{OQUAKE}}. It is used as Stage 1 of CPaceOQUAKE ({{CPaceOQUAKE}}) and CPaceOQUAKE+ ({{CPaceOQUAKEplus}}).
We use an interactive version of CPace that takes two rounds, in which there is a designated initiator and responder.
In other words, the responder only starts executing the protocol after it received the first message from the initiator.

The flow of the protocol consists of two messages sent between initiator and responder, produced by the functions
Init, Respond, and Finish, described below. Both parties take as input a password-related
string PRS and a public_context. Upon completion, both parties
obtain matching session keys if their PRS and public_context match. Otherwise, they obtain random keys. In exceptional cases, the protocol aborts.

CPace derives its generator from PRS, a channel identifier (CI), and a session identifier (sid);
CI may carry confidential information and is never sent on the wire, whereas sid is public and is
additionally bound into the session key. Accordingly, CPace uses DST as its CI and the
public_context as its sid. CPace's sid is therefore the public_context,
`EncodePublicContext(U, S)`; no session identifier is provided by the
application. The DST separates these CPace sessions from those of other configurations, and from uses of
CPace outside this document, with the same PRS and public_context.
CPace does not take aad, since CPaceOQUAKE binds aad in its second stage ({{CPaceOQUAKE}}).

The functions below are parameterized by a group environment G and a hash function H, both as
specified in {{CPACE}}. From G, they use `G.calculate_generator`, `G.sample_scalar`,
`G.scalar_mult`, and `G.scalar_mult_vfy`, the neutral element `G.I`, and the domain-separation
identifier `G.DSI`. From H, they use `H.hash`.
The transcript hash TH uses the KDF and DST of the configuration.

## Initiation {#cpace-initiation}

The initiator starts the protocol using its password-related string PRS, binding the session to the
public_context.

~~~
CPace.Init

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string

Output:
- state, opaque state for the initiator to store, comprising the discrete
  logarithm ya, which is kept secret until the protocol finishes, and the public
  point Ya
- Ya, public point, intended to be sent to the responder

Parameters:
- G, a group environment as specified in CPace
- H, a hash function as specified in CPace
- DST, domain separation tag, a byte string

def Init(PRS, public_context):
  CI = DST
  g = G.calculate_generator(H, PRS, CI, public_context)
  ya = G.sample_scalar()
  Ya = G.scalar_mult(ya, g)
  return State(ya, Ya), Ya
~~~

The initiator retains Ya in its state because the session key computed by
CPace.Finish binds the full protocol transcript, which includes both Ya and Yb.

## Response {#cpace-response}

The responder performs the same actions as the initiator.
Since it already received the initiator's message, it can immediately finish its execution of the protocol.
It outputs the shared secret, a message Yb intended to be sent to the initiator, and a transcript hash.

~~~
CPace.Respond

Input:
- PRS, password-related string, a byte string
- public_context, the output of EncodePublicContext, a byte string
- Ya, public point, received from the initiator

Output:
- ISK, the established shared secret
- Yb, public point, intended to be sent to the initiator
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- G, a group environment as specified in CPace
- H, a hash function as specified in CPace
- KDF, a KDF instance
- DST, domain separation tag, a byte string

Exceptions:
- CPaceError, raised when an invalid value was encountered in CPace

def Respond(PRS, public_context, Ya):
  CI = DST
  g = G.calculate_generator(H, PRS, CI, public_context)
  yb = G.sample_scalar()
  Yb = G.scalar_mult(yb, g)

  K = G.scalar_mult_vfy(yb, Ya)
  If K = G.I, raise CPaceError

  ISK = H.hash(lv_cat(G.DSI || b"_ISK", public_context, K) || transcript_ir(Ya, b"", Yb, b""))
  th = TH("CPace", public_context, Ya, Yb)

  return ISK, Yb, th
~~~

The functions `lv_cat` and `transcript_ir` are defined in {{CPACE}}. This document does not use CPace's associated data, so ADa and ADb are empty.

## Finish {#cpace-finish}

The initiator finishes the protocol by combining the state generated by CPace.Init and the message Yb received from the responder.
It outputs the shared secret and a transcript hash.

~~~
CPace.Finish

Input:
- state, opaque state produced by CPace.Init, comprising (ya, Ya)
- public_context, the output of EncodePublicContext, a byte string
- Yb, public point, received from the responder

Output:
- ISK, the established shared secret
- th, transcript hash, a byte string of KDF.Nx bytes

Parameters:
- G, a group environment as specified in CPace
- H, a hash function as specified in CPace
- KDF, a KDF instance
- DST, domain separation tag, a byte string

Exceptions:
- CPaceError, raised when an invalid value was encountered in CPace

def Finish(state, public_context, Yb):
  (ya, Ya) = state

  K = G.scalar_mult_vfy(ya, Yb)
  If K = G.I, raise CPaceError

  ISK = H.hash(lv_cat(G.DSI || b"_ISK", public_context, K) || transcript_ir(Ya, b"", Yb, b""))
  th = TH("CPace", public_context, Ya, Yb)

  return ISK, th
~~~

# Message Encodings {#encodings}

This appendix specifies the byte-level encoding of the messages of CPaceOQUAKE and CPaceOQUAKE+. The rules in {{Appendix B of OQUAKE}} on
parsing messages, and on specifications that define their own framing, apply to these messages as well. The requirements
on such specifications ({{Appendix C of OQUAKE}}) hold for the fields `Ya` and `Yb` as they do for the fields of OQUAKE and OQUAKE+.

## CPaceOQUAKE Message Encoding

The CPaceOQUAKE initiator message `Ya`, produced by CPaceOQUAKE.Init ({{CPaceOQUAKE}}), is encoded as:

~~~
init_msg = Ya
~~~

where `Ya` is a CPace initiator message of `Ny` bytes, the length of an encoded
element of the CPace group G, which each configuration lists ({{configurations}}).
For short-Weierstrass groups, Ya and Yb MUST use the uncompressed encoding, which
{{CPACE}} recommends.

The CPaceOQUAKE responder message `(Yb, oquake_init)`, produced by CPaceOQUAKE.Respond, is encoded as:

~~~
resp_msg = Yb || oquake_init
~~~

where `Yb` is a CPace responder message of `Ny` bytes and `oquake_init` is an
OQUAKE initiator message. On receipt, `Yb = resp_msg[0 : Ny]` and
`oquake_init = resp_msg[Ny :]`.

The CPaceOQUAKE message `msg3`, produced by CPaceOQUAKE.InitiatorFinish, is an
OQUAKE responder message ({{Appendix B.2 of OQUAKE}}).

## CPaceOQUAKE+ Message Encoding

The CPaceOQUAKE+ messages `msg1`, `msg2`, and `msg3` are encoded exactly as the
corresponding CPaceOQUAKE messages described above.

The CPaceOQUAKE+ message `msg4`, produced by CPaceOQUAKE+.ResponderContinue, is a
password confirmation challenge, and `msg5`, produced by
CPaceOQUAKE+.InitiatorFinish and consumed by CPaceOQUAKE+.ResponderFinish, is a
password confirmation response; both are encoded as described in {{Appendix B.1 of OQUAKE-PLUS}}.

## Message Sizes {#message-sizes}

The following table gives the size in octets of each protocol message under the
RECOMMENDED configurations of CPaceOQUAKE+ ({{config-cpaceoquakeplus}}), excluding any
framing added by the transport. The columns correspond to `cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4`,
`cpaceoquakeplus-p384-mlbuaskem1024-mlkem1024p384-argon2id-m65536-t3-p4`, and `cpaceoquakeplus-x25519-mlbuaskem768-xwing-argon2id-m65536-t3-p4`, respectively.
Messages msg1 to msg3 are also the messages of the corresponding CPaceOQUAKE configurations. Sizes
for the other configurations follow from their respective field lengths.

| Message | Fields                | X25519, 1024 | P-384, 1024 | X25519, 768 |
|---------|-----------------------|--------------|-------------|-------------|
|  msg1   | CPace Ya              |      32      |      97     |      32     |
|  msg2   | CPace Yb, s, T, rho   |     1692     |     1757    |     1301    |
|  msg3   | ct, h                 |     1600     |     1600    |     1120    |
|  msg4   | enc_c, client_confirm |     1184     |     1729    |     1184    |
|  msg5   | server_confirm        |      32      |      32     |      32     |

In each configuration, the largest message is msg2.

# Test Vectors {#test-vectors}

This section contains test vectors for the first configuration of each protocol in {{configurations}}.
In addition to the labels defined in {{Appendix D of OQUAKE}} and {{Appendix C of OQUAKE-PLUS}}, they use the following labels for randomness:

- cpace_ya and cpace_yb: the scalars sampled in CPace.Init and CPace.Respond, respectively
- kem_encaps_eseed: the randomness eseed of KEM.Encaps in PC.Challenge for X-Wing

They use the following labels for intermediate values:

- cpace_ISK and cpace_th: the shared secret and transcript hash output by CPace
- cpaceoquake_key: the key output by CPaceOQUAKE, i.e., SK in CPaceOQUAKE+

## CPaceOQUAKE {#tv-cpaceoquake}

This test vector uses the configuration `cpaceoquake-x25519-mlbuaskem1024`.

{::include poc/vectors/cpaceoquake-x25519-mlbuaskem1024.md}

## CPaceOQUAKE+ {#tv-cpaceoquakeplus}

These test vectors use the configuration `cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4`.
The message reg_msg is the registration message of {{OQUAKE-PLUS}}.

### Successful Run {#tv-cpaceoquakeplus-success}

{::include poc/vectors/cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4.md}

### Incorrect server_confirm

This test vector uses the inputs, randomness, and messages msg1 to msg4 of {{tv-cpaceoquakeplus-success}}.
A server that receives the following msg5 raises an AuthenticationError.

{::include poc/vectors/cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4-incorrect-server-confirm.md}

### Wrong Password

In this test vector, the client runs the protocol with client_PRS instead of the registered PRS.
OQUAKE.Finish at the server returns random_key, and the client raises an AuthenticationError on receipt of msg4.

{::include poc/vectors/cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4-wrong-password.md}

### Neutral Element

A server that receives the following msg1, in which Ya is the neutral element of G_X25519, raises a CPaceError, regardless of its other inputs.
{{CPACE}} lists further points for which CPace must abort.

{::include poc/vectors/cpaceoquakeplus-x25519-mlbuaskem1024-xwing-argon2id-m65536-t3-p4-neutral-element.md}

