# Gophair · Cross-track findings

The table is a list of unresolved questions. Update a row with links to actual notes as soon as a dependency becomes clear. For each L5 decision, add a short result, a confidence statement and the conditions that would reverse it.

| Review | Tracks | Conflict to resolve | Joint acceptance evidence |
| --- | --- | --- | --- |
| X01 | R01, R02, R03, R05, R08, R09 | [F02](notes/F02.md) separates admission, transport, key availability and playout. An early screen refresh may be unusable. A removed device must remain excluded. | Use R08’s admission record to verify the device bound to the group credential. Trace key changes, first authenticated audio, speech output, [first readable line](references/EXAMPLE.md), sender bytes and speech gaps through join and removal. |
| X02 | R03, R04, R05, R06, R08 | A router can look cheaper by sending less useful video or shifting CPU to the instructor. [F02](notes/F02.md) also identifies a key distribution mismatch. | Count clients, relays, failed joins and recovery per usable hour. Check who can derive frame keys in each configuration. Report server-held key cases separately from strict private results. |
| X03 | R01, R02, R06, R07, R08, R09 | A recording worker or stage transition may change who can see content. | Explicit policy, opt-in flow, handoff timeline, failure behavior and a list of plaintext recipients. |

### Shared evidence for the joint reviews

Apply [D013](MEASUREMENT.md) across the existing reviews. X01 separates setup, key transitions, independent decode and readable output. X02 includes steady delivery, recovery, misses, client costs and tails by matched feature pair. X03 checks authorized production overhead and declared recipients. Keep standard, strict private and production contracts distinct. None may lose WebRTC transport protection. Carry the original and extended [D016 p95 questions](MEASUREMENT.md#extended-p95-feasibility-questions) as untested aspirations into S01. Preserve the distinction between ordinary screen video, synchronized state and combined operation. Require same-event network attribution, separate regional conditions, equivalent tuned competitors and evidence for developer documentation.

### F03 · Reconnect and removal

- **X01.** [F03](notes/F03.md) adds three observations to the [F02](notes/F02.md) join trace. Correlate the R08 permission decision, last router confirmation and last safe sender transition. Check the excluded device against fresh encrypted frames independently of delivery. A pause request or an epoch number alone leaves safety unresolved. [D005](DECISIONS.md) is proposed and untested.
- **X02.** Keep a failed eligible reconnect in the workload. Separately record a correct denial after removal. Predeclare the intended attendance interval for each case. Count client work, speech gaps, refresh traffic and time lost by other students during suspension. Keep privacy failures visible even if the remaining lesson is cheaper.

### F04 · Comparison rules

- **X01.** [F04](notes/F04.md) uses R08’s original request ID, admission and revision history. Measure permission revocation, delivery cutoff, cryptographic exclusion and total removal from the first submission through retries. Pair potential exposure with actual frame and decryption evidence. Missing sender evidence precludes a pass. Self-hosted token invalidation and equivalent admission checks need verification.
- **X02.** Use the same request timeline to measure interruption, recovery and student-seconds lost. Keep separate schedules for the steady class and the removal case. Track security failures, availability losses and correct denials independently. Require privacy parity and matched client costs before interpreting savings. [D006](DECISIONS.md) leaves numerical limits open for calibration.

### F05 · Foundation review

The maintainer accepted F01–F05 after [F05](notes/F05.md) passed independent review. [D007–D009](DECISIONS.md) carry the [F04 method](notes/F04.md) into Level 1. Replay timings are proposed inputs. Numerical limits still require independent calibration. All nine open questions in F05 remain research tasks.

- **X01 and X02 · Safe exclusion versus uninterrupted speech.** Keep access cutoff (P and D) distinct from K. A pause request cannot prove a sender stopped. Include all six measurements and charge lost eligible time. Record the ordering actually observed. A delayed acceptance rejected after reconnect cannot by itself prove expiry enforcement.
- **X02 · Comparable protection versus cost savings.** Retain 500 scheduled student-minutes for normal, eligible reconnect and unauthorized removal scenarios. Only the authorized minute-six removal has 495. A cheaper stack with weaker admission enforcement or shifted client work cannot win on that basis. Preserve X02’s no-loss check alongside the provisional margin until calibration and explicit resolution.
- **X03 · Scope.** A separate produced event needs explicit opt-in and a list of plaintext recipients. No classroom result authorizes or predicts that transition.

### R01.L1 · Private screen delivery

- **X01.** [R01.L1](notes/R01.L1.md) separates browser consent, publication and subscription rights, two protected hops, member keys and a usable decoder reference. A new viewer can authenticate a frame yet lack a prior picture. Correlate the sender switch, first independently decodable picture for the selected encoding and first correct visible line. Preserve exclusion through repairs and queued traffic. R02 and R09 still need to verify the device and sender binding.
- **X02.** The maintainer accepted R01.L1 and [D011 under D012](DECISIONS.md), subject to validation. Check both revision and critical characters in the final synthetic viewport under the accepted F04 clocks. A legible edit can coexist with an exposed first frame. Report protection separately. Record the codec and selected network path during the edit on each hop, since both can change. R04 and R05 should distinguish lost edits from incomplete observations and account for refresh bytes, speech disruption and observer load. The effect of a fresh picture after a key change remains unknown.
- **Reference scope.** [D010](DECISIONS.md) registers go2rtc for [browser playback](tracks/R01.md), [router behavior](tracks/R03.md), [repair and queues](tracks/R05.md) and [protocol adaptation](tracks/R07.md). Only the pinned browser selection example was examined here. No comparison candidate or privacy boundary changed.

### R02.L1 · Membership and encryption

- **X01.** [R02.L1](notes/R02.L1.md) and [D014](DECISIONS.md), accepted as methodology under D015, separate the accepted roster, endpoint key installation and actual publisher switch. Joiners need a current decodable picture. Exclusion requires verified safe transitions or enforceable stops at all potential publishers, even if routes already stopped. R08 and R09 must bind device evidence to the right admission. Preserve F04’s six measures through conflicts and distinguish timely recovery from safe exclusion.
- **X02.** Separate per-association, per-packet, per-protected-unit and per-change work. Report client and server burden and the last required transition. The proposed p95 of paired edit-delay increments is open for calibration. A standard meeting can only be a diagnostic for the E2EE difference. A missing eligible output cannot disappear from the score.
- **X03.** Keep profile and recipients explicit through admission, replacement and playback. A missing private capability requires a clear refusal or suspension. A production processor with content keys creates a different trust boundary. Membership alone cannot establish instructor authorship against an insider or prevent copying.

### R09.L1 · Access and content protection

- **X01.** [R09.L1](notes/R09.L1.md) traces a video-only replacement device and a stale source subscriber. Under [D017 accepted with D018](DECISIONS.md), bind each authorized object and action to its permitted devices and current generation. For a full removal verify permission, delivery and key exclusion for all affected scopes, including queued deltas, snapshot fetches and isolated writers. Distinguish positive controls with remaining readers from verified final-reader suspension and fresh restart. Silence cannot prove exclusion. A correct refusal and a failed eligible return can coexist.
- **X02.** Keep ordinary video independently usable and observable under D011. A local editor render cannot rescue a missed video edit. Report synchronized state and combined results separately, including recovery bytes, device cost, critical characters and speech-to-edit skew. For every synchronized edit score signed presentation offset and causal delay independently, with an instructor responsiveness guard. Compare like-for-like trust and disclosure only.
- **X03.** Recheck explicit opt-in for any production recipient. Archive playback, slide assets, source files and live viewing can have different audiences. Withdrawal can limit future access. It cannot recall prior plaintext. A session mark is fallible evidence with its own readability and privacy costs.

### R04.L1 · Classroom quality under pressure

- **X01.** [R04.L1](notes/R04.L1.md) requires the chosen encrypted target to have complete protection units, accessible dependencies and a safe switch. Record whether a lost edit originated before encoding, in delivery, at a key transition or after decoding. Preserve uncertainty if the origin cannot be established. A refresh must preserve exclusion.
- **X02.** [D019, accepted under D020](DECISIONS.md) follows Noor through 3 Mbps → 600 kbps → 3 Mbps separately from F04’s primary and stress conditions. Distinguish path congestion, publisher contention, receiver overload and SFU backlog. Pair speech and visual events. Count the required camera and effects on other students. Recovery cannot undo a missed edit. Compare equivalent tuned controls before crediting optional lesson intent.
- **X02 and X03.** Keep independent video, synchronized state and combined scores, the two D018 editor clocks and instructor guard. A better offset bought by delaying the instructor has no causal benefit. A lesson label, camera requirement or asset right cannot be assumed to transfer to another teaching situation or produced event.

### Application policies and engine guarantees

Under [D020–D023](DECISIONS.md) apply the [configuration record](POLICY.md) within every track. Keep the fixed Softiq workload while testing reusable mechanisms. Distinguish an application’s requested plan, the authorized resolved version, installed routes and observed output. Measure validation, propagation, overlapping versions and extension costs. Reject any policy path that bypasses session guarantees.

- **X01.** Verify grants across view changes, reconnection, stale revisions, old repairs and object withdrawal. A selected view cannot grant access. Maintain strict E2EE and require evidence of authorized current output.
- **X02.** Softiq’s instructor selects mandatory content. Pins affect permitted optional content only. For programming, reduce optional camera quality then suspend only affected delivery if necessary. Restore safely. Report degradation separately and retain F04’s required camera. Pair aggregate results with [individual and subgroup harm](MEASUREMENT.md#individual-harm-and-competitive-claims). Pursue no-loss superiority. A cost tradeoff requires accepted calibrated tolerances and floors. The one-point case remains provisional. Reject unacceptable regressions and withhold claims when evidence is incomplete.
- **X03.** A preset or custom route cannot admit a new plaintext recipient. Keep explicit enrollment, separate authorization and consent for production. No implicit migration from private service.

### R03.L1 · Independent forwarding

- **X01.** [R03.L1](notes/R03.L1.md#removal-and-shutdown) and [D024 accepted under D025](DECISIONS.md) distinguish cancelling a queue, the last possible local submission, subsequent wire departure and cryptographic exclusion. Verify every affected transport, generation and repair path before confirming D. An unobserved downstream queue leaves enforcement open.
- **X02.** One immutable fragment may reduce queued copies while private outgoing protection, descriptors and repair mappings still scale with destinations. Bound work and retained bytes across rooms. Check shared socket waits, scheduler delay, pacing, queue age, missing output and the other 49 receivers alongside Noor. Arithmetic is illustrative. Compare with fresh copies before crediting complexity.
- **X03.** Check lifetime and fresh authority separately for any added output. A compatible payload creates no right to reuse a subscription or deliver prior history. The [pinned go2rtc example](notes/R03.L1.md#9-a-supplementary-source-example) illustrates buffered delivery only. No primary comparisons or privacy requirements changed.

### R05.L1 · What a repair can still save

- **X01.** Under [D025 and the D027 acceptance of D026](DECISIONS.md), match protected feedback to the original output across rollover, delayed reports, switches, generation changes and key transitions. An evicted old packet can share a number with a new one. Require unambiguous authority and identity for media, repairs and parity through final submission. Verify a usable current refresh after key change. Never postpone withdrawal for batching.
- **X02.** [R05.L1](notes/R05.L1.md) separates original presentation, remaining reference usefulness, authorization cutoff and maximum retention. The 655.36-second cycle at 100 packets/s can occur within warm-up plus scoring. That is arithmetic only. Preserve any missed E42 even if a late repair restores E43. Attribute later benefit only with [D027’s eight observations](MEASUREMENT.md#recovery-attribution). Internal frame history can advance before decoder submission, and renderer handoff cannot prove presentation. Include duplicate work, queue age, fresh speech, individual harm, all 49 peers and restoration from 600 kbps. Keep camera degradation separate from full service.
- **X03.** Additional paths, retained parity and refreshes need their own audience checks and costs. Neither a request nor a production role implies access to historical private media. [Policy choices](POLICY.md) remain distinct from engine invariants, Softiq priorities and project evidence rules.

### R08.L1 · Room authority and effect completion

- **X01.** [Noor’s race](notes/R08.L1.md#noors-reconnect-and-removal) and [proposed D028](DECISIONS.md) distinguish retrying a committed invitation from refreshing a conflicting removal. The first response may vanish while its effect survives. Track session, owner term, admission, generation and actual route and publisher coverage. Validate P, D and K separately, including outstanding repairs and restart. Store loss, delayed events or process exit cannot certify exclusion.
- **X02.** Hold lifecycle and durability promises constant across embedding and service boundaries. Preserve scheduled denominators, per-device gaps, per-participant interval unions and actual output under D027. Keep added storage and shutdown faults separate from F04. Charge client, event, retry, storage, cleanup and failure costs. A bounded notification queue cannot compensate for a blocked withdrawal path.
- **X03.** Reconcile each separately authorized worker, job and recipient. A terminal session event does not prove downstream stop, key retirement or deletion. Replay must not start a second job or restore withdrawn rights.
- **R06 handoff.** Investigate whether adding a router or region changes the authority needed for competing grants, failure containment and proof of the last effective cutoff. Keep cross-region coordination separate from ordinary packet processing.

## S01 · Final review

Use [the report template](templates/REPORT.md). Every main recommendation needs at least one traceable note. Include deferrals and contradictions. A design that wins in isolation must survive the joint review or be revised. Prioritize the stated privacy boundary and usable quality over a local performance improvement.
