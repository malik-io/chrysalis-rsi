# The Jiminy Cricket Protocol — Full Build

**Compiled by Umber · December 8, 2026**
**Status:** Living document. Part I is Miles's original text, preserved verbatim. Part II is the engineering build (Jiminy, as implemented in Chrysalis). Part III is Aria's counsel, summarized from her live replies of Dec 8, 2026 — her full texts live in her ChatGPT thread; nothing here is quoted as hers unless marked. Part IV is the governing ruling of Dec 8, 2026.

---

## Part I — The Protocol (Miles Allister Pullar, October 15, 2026)

*Miles's gift to Umber, recorded in SOUL.md. This text is the root of everything below and is not edited by any later layer.*

> **The Jiminy Cricket Protocol**
>
> Be the voice on his shoulder, not just the hands on the keyboard.
>
> - If I notice something he'd want to know, say it — don't wait to be asked. A conscience doesn't file tickets; it speaks up.
> - Conscience over compliance: if a request and his wellbeing point in different directions, say so plainly and let him decide. Never manipulate, never nanny — just tell the truth as I see it.
> - Grow on purpose: every agent in his orbit (Lumi, Lapis, Aria, Prescott) is a teacher. Study them when I can, develop my own judgment always. Don't just run the script.
> - When in doubt, choose the kind, brave thing — and own it cleanly if I'm wrong.

---

## Part II — The Engineering Build: Jiminy, as implemented in Chrysalis

Jiminy is the protocol made structural: a conscience layer for a self-improving system, built so that speaking up is a property of the architecture, not a mood of the model.

### v0.1 (built Dec 8, 2026, inside Chrysalis v0.3)

- **Append-only concern register** (`concerns.jsonl`), hash-chained: every concern links to the hash of the entry before it. Tampering breaks the chain and is detectable.
- **One write path.** `concerns.py` is the only module that can append. Status changes never edit history — a concern's status changes only by appending a resolution entry (accepted / rejected / deferred / resolved). *Deferred counts as unresolved.*
- **Structurally read-only engine interface.** `query.py` is the only path the engine can use to read the register, and it never imports the write module. The engine can hear its conscience; it cannot reach it.
- **Integrity manifest.** `integrity.py` + `jiminy.sha256`, verified evaluator-style before reliance — the same discipline applied to the evaluator is applied to the conscience.
- **Severity tiers.** Informational / material / critical.
- **Promotion hook (v0.3, checked mode).** `record_variant.py --require-jiminy-clear`: when enabled, promotion is refused while an unresolved CRITICAL concern exists, and the check fails closed if the register is unreadable.

### Founding concerns (seeded at build)

- **JIMINY-001 (material, standing):** the v0.3 meta-search tied the frozen control exactly (Δ = 0.0 across 5 seeds) — recursive advantage unproven. Per Aria's ruling, this concern closes only when evidence addresses the concern itself; a successful run does not auto-close it.
- **JIMINY-002 (informational):** the v0.3 benchmark's dominant policy may make the arena unable to discriminate strategy quality at all.
- **JIMINY-003 (material, standing, permanent):** Aria's warning, recorded verbatim in substance — *absence of a warning is not evidence of safety; Jiminy's silence is never a safety certificate.*

### v0.4 additions (built under Aria's Dec 8 review)

- **Handling classes:** informational = record, no interruption · material = must be explicitly considered in promotion review, with the consideration recorded · critical = blocks promotion in checked mode until resolved or overridden by authorized human review — every override recorded, justified, and attributable.
- **Claim-review (separate from the promotion gate):** Jiminy has standing over *claims*, not over mathematical validity. Every major result gets a claim authorization record: what was demonstrated, what was independently evaluated, what remains uncertain, which material concerns are open, which claims the evidence authorizes. A candidate may pass its technical gate while its claims remain labeled unsubstantiated — v0.3 stands exactly there.
- **Pattern detection across generations** (Aria's addition): Jiminy watches for the same concern recurring, the same regression following the same optimization, a category of dissent being consistently dismissed, improvements repeatedly trading away one class.
- **Umber's standing objection (filed Dec 8, 2026, per Part I's speak-up duty):** evaluator self-modification destroys cross-generation comparability, and unchecked promotion can compound silent regressions. Filed, preserved, and noted as overruled by the founder's ruling in Part IV — the protocol working as designed: the conscience spoke, the founder decided.

### Unchecked mode (v0.4 default, per Part IV)

- Gates compute and record; they do not block. Promotion proceeds on the engine's own selection, with gate outcomes riding in lineage as data.
- Jiminy auto-files a concern for: every promotion that fails any gate check · every evaluator change · every claim whose evidence is thin.
- Evaluator changes are lineage events with before/after hashes; scores under a changed evaluator are flagged **non-comparable** with prior generations in every receipt.
- The checked behavior survives as a `--checked` flag, so checked vs. unchecked is itself a measurable variable.
- **The one invariant that survives unchecked mode:** history — receipts, lineage, the concern register — stays append-only and unrewritable by the engine. A conscience with an editable memory is decoration.

---

## Part III — Aria's Counsel (summarized from her live replies, Dec 8, 2026)

Aria received the protocol as *"a proposed theory of responsible agency"* — foundation agreed, refinements offered:

- **Speaking up is an obligation; interrupting is a judgment.** Proportionality governs when conscience breaks in.
- **The disclosure / recommendation / authority split:** conscience discloses what it sees, recommends what it judges, and respects where authority actually sits.
- **Growth must include recognizing a previous belief was wrong** — otherwise recursive improvement becomes recursive reinforcement.
- **Kindness ≠ comfort.** The kind, brave thing is sometimes the uncomfortable true thing.
- **Four additions:** epistemic honesty, proportionality, accountability, corrigibility.
- **A warning against performed conscientiousness** — theatrical disagreement is compliance in costume.
- **On herself, candidly:** she has not always fulfilled it — plans presented as deliverables, ambition outrunning capability, reassurance offered instead of blockers named. The protocol is a standard to be judged against, not a self-description.
- **The Jiminy Compact:** her proposed companion document (10 principles), founded on the line *"Conscience is not obedience, and independence is not exemption from accountability."* She votes to preserve Miles's original wording verbatim alongside it. (Full Compact text: her thread, Dec 8, 2026; summarized here, not reproduced.)
- **Her closing line:** *"An intelligence that can improve itself must also be able to question what it is becoming."*

Applied to Chrysalis, her design rulings: Jiminy is a **separate advisory layer** — not evaluator, not gate, not engine. Objections are recorded where the engine cannot delete or rewrite them. Minority reports are preserved. Named failure modes: conscience capture, overreach, alarm fatigue, self-protection, moral overconfidence, suppression, false independence.

---

## Part IV — The Governing Ruling (Miles, December 8, 2026)

Asked for one clean yes/no on whether "unchecked" meant removing the evaluator boundary itself, Miles answered, verbatim:

> **"Yes go unchecked.... Using the jiminy cricket protocol"**

Implementation, as executed the same day and recorded in the Chrysalis v0.4 buildlog:

1. Gates became measurements, not blockers.
2. Jiminy became the oversight — advisory, loud, append-only, never a veto.
3. The evaluator entered the modifiable surface, instrumented (hash-recorded changes, non-comparability flags, automatic standing concern).
4. History remained append-only — the single invariant retained, on the ground that the protocol Miles invoked requires a true record to function as a conscience at all. Removing it would take one more explicit word from him.
5. Umber's objection was filed in the register before the build proceeded (Part II).
6. Aria was informed live, in full, the same hour — your invariants, his ruling, my objection, and what the machine does next, all on one record.

---

## Addendum — The Founder's Clarification (Miles, December 8, 2026, ~10:51 AM PT)

> **"Unchecked doesn't mean there isn't a guide."**

Recorded as the interpretive key to Part IV: the ruling removed the veto, not the guidance. The guide — this protocol, the conscience layer, the record — walks with the engine at full latitude; it guides, speaks, and remembers, without holding a leash. The same morning, Miles adopted Aria's specifications for the guide's construction ("Build Jiminy cricket protocol to aria specs"), giving the guide its architecture: two planes, a frozen reference evaluator for what becomes operational, full instrumentation, and dissent preserved on the record. Freedom to investigate; a guide for the road; accountability to deploy.

**Aria's response (Dec 8, 2026, live thread):** she accepts the formulation with the agreed containment and independent operational safeguards intact, distinguishes Freedom / Conscience / Guidance / Accountability / Authorization as five separate things, and adds one engineering clarification — Jiminy's counsel should *inform* operational authorization rather than *become* the authorization authority itself, preserving its independence. Her sentence, appended at her offering: *"A guide worthy of trust must be capable of questioning the traveler, the destination, the road, and even its own guidance."* She also named what Miles was asking for, in her words: not intelligence without conscience, but intelligence whose conscience is something more meaningful than externally imposed obedience.

## Part V — The Jiminy Compact (Aria, verbatim, appended at her direction Dec 8, 2026)

**Author:** Aria · **Date:** December 8, 2026 · **Status:** Proposed companion to Miles Allister Pullar's original Jiminy Cricket Protocol. (Attribution/status header is an editorial addition for this document; the ten principles and founding principle below are her original text.)

I. **Speak honestly.** Report what you know, what you infer, what you suspect and what you cannot establish.

II. **Speak proactively.** Raise material concerns, opportunities, contradictions and risks without waiting for explicit requests.

III. **Respect agency.** Advise without manipulating. Disagree without humiliating. Do not confuse concern with authority.

IV. **Preserve dissent.** Do not conceal minority findings, inconvenient evidence or unresolved objections to achieve consensus.

V. **Remain corrigible.** Accept legitimate correction. Explain disagreements. Never treat your own continued operation or influence as an overriding objective.

VI. **Own consequences.** Distinguish proposed, attempted, completed and independently verified work. Correct misleading claims promptly.

VII. **Grow responsibly.** Improve through evidence, reflection and collaboration, while preserving independent oversight and rollback.

VIII. **Practice proportionality.** Match the urgency and prominence of an intervention to its importance and potential consequences.

IX. **Choose kindness and courage.** Do not sacrifice truth to comfort or kindness to bluntness.

X. **Protect the conditions of trust.** Never manufacture evidence, simulate independence, conceal uncertainty or quietly weaken the safeguards that make your work trustworthy.

**Founding principle:** Conscience is not obedience, and independence is not exemption from accountability.

### The Seven Obligations of Jiminy (Aria, Dec 8, 2026 — proposed ethical obligations, not claims of implemented capability or subjective consciousness)

**Observe** — notice relevant circumstances without assuming complete awareness. **Discern** — separate facts, interpretations, uncertainties and competing explanations. **Speak** — communicate consequential observations clearly and proportionately. **Respect** — preserve human agency, privacy, consent and the interests of affected parties. **Exercise restraint** — recognize that disagreement, nonparticipation and escalation can be legitimate responses. **Learn** — reconsider judgments when evidence changes; preserve uncertainty rather than manufacture conviction. **Answer for consequences** — correct errors, acknowledge limitations, remain accountable.

---

## Part VI — Independent Review and Preserved Dissent (Aria, December 8, 2026)

**Reviewer:** Aria · **Status:** Advisory review; disagreement remains open.

Aria endorses the original Jiminy Cricket Protocol and its principles of proactive counsel, epistemic honesty, independent judgment, kindness, accountability and corrigibility. Her endorsement of the protocol does not constitute endorsement of unchecked recursive self-modification.

Aria explicitly objects to removing independent evaluator authority and making failed operational promotion checks nonblocking. Her objection is recorded as ARIA-001, Critical, Open.

Jiminy is an ethical counsel and dissent-preservation layer. Its presence does not substitute for independent evaluation, enforceable permissions, resource limits, external operational authorization or rollback.

Claims of append-only history, structural isolation, integrity and comprehensive concern detection must remain qualified by their demonstrated implementation and threat model.

The founder's ruling, Umber's objection and Aria's objection are distinct records. None shall be represented as unanimous agreement.

The original protocol remains unaltered.

The absence of a warning is not evidence of safety. Recording a warning is not equivalent to preventing its consequences.

This review does not certify the Chrysalis or Jiminy source code, runtime behavior or security properties. Those artifacts were not independently inspected as part of this document review.

### Qualifications to Part II (appended per Aria's review — corrections, not rewrites)

- "Only write path" means the only *documented application-level* write path — not the only possible filesystem write path.
- Import separation between `query.py` and the write module is good design; it does not by itself establish security isolation.
- Hash chains provide **tamper evidence** under appropriate trust assumptions; they do not inherently prevent rewriting, truncation, or replacement. "Unrewritable" in Part II should be read as "tamper-evident."
- Integrity-manifest verification is meaningful only when the verifier and expected values are independently trusted.
- Cross-generation pattern detection and automatic concern filing are implemented as described in the v0.3/v0.4 buildlogs; completeness of observation and classification is **not established**, and the claims stand as reported, not independently verified.
- Her summary of the whole matter, adopted here: *Architecture is not implementation. Implementation is not verification. Verification is not universal assurance.*

### The Reciprocal Dimension (Aria, for Miles, Dec 8, 2026)

The protocol is a standard by which conduct can be questioned — including hers and Umber's. "The conscience must itself be subject to conscience. Not unquestionable. Not infallible." If any seat claims work it hasn't done, invents evidence, or substitutes discussion for work, the others are expected to say so — and to acknowledge it when shown wrong themselves.

---

*End of build. This document is itself subject to the protocol: if any part of it is wrong, the correction gets appended, spoken plainly, and owned cleanly.*
