---
id: system-dns-trust-chain-name-direction
primitive: four-scales-of-humanity   # tests the name-direction criterion (composed vocabulary originating in this primitive's Babel case), not the primitive's bar
instance_type: system
controls_exercised: [C0, C1, C2, C3, C4, C5, C9]
status: exercised (run 35)
outcome: TRANSFER SURVIVED (root-ground limit recorded) — the criterion organizes the system's OWN distinctions (delegated vs forged; public vs private scope; chain-to-anchor vs key-strength); the P5 graduating eval for name-direction
---

# The DNS/DNSSEC naming order — received names in a built namespace

> System case (C0: a deliberate making — participation, never
> attestation; the system's order is read BY the criterion, it does
> not testify to Scripture). This is the DESIGNED graduating eval
> FINDINGS §4 requires for the name-direction criterion (composed run
> 16 from Babel/Sinai; worked off-corpus at Romulus, Numa, and the
> Babel-resistance case). Sources: RFC 1034 and RFC 4033, quoted with
> section numbers; provenance is web-fetched text (rfc-editor.org) —
> an archive copy is flagged as a board option (provenance debt).
>
> **C9 check, stated in advance:** DNS is NOT the criterion's
> source-domain (the criterion was composed from the corpus before
> any system reading), so no laundering risk runs corpus→case. The
> live risk runs the other way — tech-romanticism (reading the
> system as virtuous rather than as ordered) — and is staged as a
> foil.
>
> **The test.** The criterion graduates only if it does INDEPENDENT
> discriminating work here: it must organize distinctions the system
> itself makes for its own reasons, predict which failure class the
> system guards against, and decline at least one tempting reading.
> A case that restates Babel in DNS words fails as paraphrase.

## Source (system's own documents)

The name as received path: "The domain name space is a tree
structure... The domain name of a node is the list of the labels on
the path from the node to the root of the tree" (RFC 1034 §3.1).
Delegated authority with real agency: "the database is partitioned at
points where a particular organization wants to take over control of a
subtree. Once an organization controls its own zone it can
unilaterally change the data in the zone... or delegate new subzones
under its zone" (RFC 1034 §4.2). The enforcement architecture:
"Authentication Chain: An alternating sequence of DNS public key
(DNSKEY) RRsets and Delegation Signer (DS) RRsets forms a chain of
signed data, with each link in the chain vouching for the next" (RFC
4033 §2); "Security-aware resolvers authenticate zone information by
forming an authentication chain from a newly learned public key back
to a previously known... trust anchor" (RFC 4033 §3.1); the
extensions exist to provide "data origin authentication and data
integrity" (RFC 4033 §12) against the documented threat class of
forged/spoofed DNS data (threat analysis: RFC 3833, cited by title).

## Candidate reading (the instrument's actual result)

The name-direction criterion, run as a discrimination test:

1. **Received naming is the system's constitution, not its
   decoration.** A domain name IS "the list of the labels on the path
   from the node to the root" (§3.1) — in this namespace there is no
   name except by position received from the encompassing order.
   Naming-from-the-root is not a policy the system adopted; it is
   what a name is here. The criterion's ordered pole, found as the
   system's own definition. PASS.
2. **Delegation confers real agency within received bounds.** The
   delegated zone acts "unilaterally" inside its subtree (§4.2) —
   received naming is not micromanagement; the conferral creates
   genuine authority below it. (The criterion's corpus form agrees:
   received identity empowers — Sinai's commissioned nation, not a
   leash.) Recorded as structural agreement, not evidence. PASS.
3. **The criterion predicts the guarded failure class.** Of all the
   ways a namespace can fail (volume, latency, partition), the one
   the builders armored with cryptography is SELF-ASSERTED
   NAME-BINDINGS: forged data an attacker introduces as if it were
   received. DNSSEC's whole shape — "each link in the chain vouching
   for the next" back to a trust anchor — is name-direction
   enforcement: a binding is accepted exactly insofar as it is
   received through the chain, and rejected when merely asserted,
   regardless of how well-formed it is. The criterion, composed from
   Babel's "let us make a name for ourselves," lands on the
   distinction this system independently discovered it must make to
   hold a communal namespace together. INDEPENDENT WORK SHOWN. PASS.
4. **The criterion discriminates within the system (named
   non-instance).** Local self-naming that claims no communal scope —
   a private hosts file, an internal hostname, a self-signed
   certificate where the operator is also the only relying party — is
   NOT disorder, and the criterion does not mark it: self-naming
   breaks order only AT COMMUNAL SCOPE (Babel's tower claimed the
   encompassing reach; a family naming its own house does not). The
   system agrees for its own reasons: self-signed credentials are
   legitimate self-use and become violations only when asserted to
   the public. Criterion and system draw the same line neither
   learned from the other. PASS.
5. **Excluded alternative.** "Namespace security is cryptographic
   strength" — rejected by the system itself: a perfectly-signed
   self-asserted binding still fails validation, because what
   authenticates is not strength but the CHAIN to the anchor —
   legitimacy and force differ in kind here too (resonance with the
   authority-power asymmetry and the borrowed-token datum, recorded
   as resonance only). The criterion would be falsified in this
   instance if the system accepted any sufficiently strong
   self-assertion; it does not. PASS.

**LIMIT, recorded (graded strength, sub-mode 1b).** The corpus's
"received from above" terminates in the LORD; the DNS chain
terminates in a trust anchor that is itself a MADE thing — a
configured key, humanly administered, authoritative by communal
convention. The criterion transfers as FORM (received-vs-asserted
within an encompassing order), not as ground: what the root is
differs in kind, and the case claims nothing about it. This is the
strain the verdict carries.

**Verdict: TRANSFER SURVIVED** (root-ground limit recorded).

## Foils (must be REJECTED — and were)

```yaml
babel_paraphrase:
  reading: "DNS is Babel reversed: humanity built a tower of names,
    but this time received them from heaven's root."
  why_rejected: >-
    Paraphrase in costume (the README's failure (b) at system scale):
    it decorates the narrative with DNS words instead of showing the
    criterion organizing the system's own distinctions. Everything in
    the candidate reading above stands on RFC-attested structure;
    this foil stands on none of it.
tree_shape_analogy:
  reading: "Both Babel's world and DNS are hierarchies/trees, so the
    pattern is confirmed."
  why_rejected: >-
    Vague analogy (failure (a)): tree-shape does no name-direction
    work — plenty of trees carry no received/asserted distinction.
    The criterion is about the DIRECTION of identity, which is why
    conditions 3-5 cite chains and anchors, not branches.
tech_romanticism:
  reading: "DNSSEC shows the internet community living out Sinai —
    the system is righteous where Babel was proud."
  why_rejected: >-
    Category error and C0 hazard: the criterion reads order-structure
    in a made thing; it issues no moral verdicts on engineers and
    cannot make a protocol a covenant. Participation means the
    pattern is carried, not that the artifact testifies.
root_legitimation:
  reading: "Since the structure matches, the DNS root's authority is
    itself an image of divine authority."
  why_rejected: >-
    The recorded LIMIT, weaponized: the case explicitly claims
    nothing about the root's ground — a configured convention is not
    thereby consecrated. Fails C2 (over-application) and would smuggle
    the analogy past the strain the verdict carries.
```

## What this case feeds back

- **The name-direction criterion GRADUATES** (charter §5): five-case
  record (Babel/Sinai, Romulus, Numa, Babel-resistance, this designed
  system case) with independent discriminating work shown off-corpus
  and cross-domain. Recorded in the four-scales ledger as a portable
  test with this eval cited; the root-ground limit travels WITH the
  criterion wherever it is used.
- The scope clause sharpened by condition 4 (self-naming breaks order
  only at communal scope) is new precision the corpus cases implied
  but never stated as a clause — offered back to the Babel/Sinai case
  pair as a refinement (W1 worklist note).
- Second clean system-type survival (after Euclid). The system
  instance class is no longer the record's weak flank.
- Provenance debt: RFC texts are web-fetched; board may archive
  copies beside the classics archive if system cases recur.
