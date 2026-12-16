# Decision history

## D001 · Scope · 15 December 2026

The goal is a reusable open-source Go communications project. Softiq is a later integration target. Research comes first. Each research area follows a five-level pyramid. No framework, cryptographic implementation or production launch has been selected.

## D002 · Working assumptions · 15 December 2026

Use the original plan’s nine tracks. Start with the 50-student editing class from [F01](notes/F01.md). The 15% cost hypothesis and numerical quality thresholds are provisional. Change them openly before evaluation if calibration requires it. The proposed process is one step per session by default. Revisit if dependencies block parallel investigation.

## D003 · Project name · 15 December 2026

The maintainer chose **Gophair**. Use `gophair` for the repository and proposed Go package. Keep the original two-tone wordmark and Pip the gopher. The [identity guide](BRAND.md) includes the artwork credit. This naming decision leaves F02 as the next research step.

## D004 · Private join evidence · 15 December 2026

Proposed research rule from [F02](notes/F02.md). Track admission, secure transport, group key installation, authenticated media and speech output separately. A single connected event is simpler to collect but can precede usable speech. RFC 9605 §4.4.4 permits a frame to arrive without a usable key, and WebRTC playout counters can include synthesized samples.

For R01, R02, R08, R09 and X01, correlate the same device and session across those observations without logging secrets. This adds client instrumentation and privacy costs. Keep configurations that expose frame keys to the application server separate in X02. Revisit the observations if a controlled output check shows a simpler reliable proxy. No cryptographic stack selected.

## D005 · Private removal evidence · 15 December 2026

Proposed research rule from [F03](notes/F03.md), extending D004. For one device admission across replacement connections, report access cutoff after the room owner revokes permission and every affected router confirms enforcement. Separately report future media exclusion after verified removal from the group and a safe switch or verified stop for every potential publisher. Require both before declaring completion. Request a pause on uncertainty and distinguish requested from confirmed suspension.

Using one disconnect event or one MLS Commit would be simpler. RFC 8445 §9 permits traffic during a restart, RFC 9420 §14 covers competing changes, and DAVE documents a delay between membership and sender transitions. A conservative pause can cost speech and usable minutes. R02, R03, R05, R08 and R09 should test stale commands, queued packets and isolated publishers together in X01. Revisit if device binding or sender evidence cannot be verified, or a simpler approach demonstrates equivalent exclusion under those failures.

## D006 · Comparison rules · 15 December 2026

The maintainer reported that F03 passed independent review and requested R08 in both X01 dependency lists. Its admission record ties the removal to the right device. The maintainer also requested six measures starting at the original moderator submission, including conflicts, retries and reconciliation. [F04](notes/F04.md) defines their evidence and calculations for review.

Freeze the request clock, separate P, D and K evidence from D005, scheduled attendance and outcome categories for research. A successful retry alone hides waiting time. Counting connected participants alone hides failed eligible returns. Preserve exposure observations separately from interruption and confirmed security failures. The extra endpoint and router observations cost instrumentation time and require clock calibration.

Keep D002’s numbers provisional. F04 proposes a stronger evidentiary bar for claiming at least 15% savings than a positive interval and a 15% estimate. Revisit before evaluation using separate calibration data, or if X01 cannot verify membership, X02 cannot match delivered quality and cost, or the self-hosted reference lacks equivalent admission enforcement. No expenditure or product choice approved.

## D007 · F04 methodology accepted · 15 December 2026

The maintainer accepted [F04](notes/F04.md) after independent review, including privacy parity, separate calibration, all six removal measures and D006’s stronger interval requirement. To claim at least a given saving, the lower confidence bound must reach it. The target itself remains provisional. This replaces the weaker study §14 interpretation that a positive interval plus a point estimate at the target suffices.

For X01 and X02 the independent script fixes scheduled student-minutes at 500 for normal, eligible reconnect and unauthorized removal runs, and 495 for authorized removal at the start of minute six. Observed connections would let a system erase failures. F04 v1.1 proposes an additional invitation for Noor with a delayed acceptance. It preserves the two speaking turns. Those offsets are replay inputs. Revisit the script if it misses the intended races, retaining every attempt.

## D008 · Shared foundation review · 15 December 2026

[F05](notes/F05.md) recommends beginning Level 1 across all nine tracks after independent review. Waiting for calibrated prices and a selected implementation would delay the work needed to identify comparable systems. The counterexamples and source checks support defining research questions now. They cannot establish feasibility, a cost advantage or product readiness.

X01 must preserve verified exclusion even if safe suspension interrupts the lesson. X02 must charge that interruption and the cost of equivalent enforcement. Keep the no-loss check visible until an explicit quality margin is settled. X03 requires a distinct consented production boundary. Reopen the earliest affected note on contradictory evidence as described in F05. See D009 for the review outcome.

## D009 · Foundation accepted · 15 December 2026

The maintainer reported that [F05](notes/F05.md) passed independent review and accepted F01–F05. Proceed one item at a time through Level 1 across the nine tracks. D008’s conditions stand. Acceptance covers the research method. Feasibility, device and publisher verification, reference parity, calibration, prices, client budgets and X02’s possible quality margin remain open. Keep the [F04](notes/F04.md) limits provisional and the F05 reopening criteria in force. No architecture, experiment, spending or production milestone is approved.

## D010 · Supplementary reference · 15 December 2026

The maintainer supplied [AlexxIT/go2rtc](https://github.com/AlexxIT/go2rtc/tree/415368ebebe2bb82d56df48c41433ed128abfb3e) at commit `415368ebebe2bb82d56df48c41433ed128abfb3e`. Use the scoped questions in [R01](tracks/R01.md), [R03](tracks/R03.md), [R05](tracks/R05.md) and [R07](tracks/R07.md). A streaming bridge offers useful comparisons at individual boundaries. Keep all primary candidates and the queue intact. Differences in source media, encryption, fan-out and client work can limit transfer. Require matched evidence before adopting a mechanism or claiming an advantage.

## D011 · Evidence of a displayed edit · 15 December 2026

Accepted subject to validation under D012. Originally proposed in [R01.L1](notes/R01.L1.md), extending D004 and applying [F04](notes/F04.md) to screen output. Correlate a unique synthetic revision and its exact critical text at source and in the student’s composed viewport. Time first readable content separately from later edits. Bound sampling and clock uncertainty. Preserve an observed miss through replacement and distinguish it from missing evidence.

Packet, decoder and compositor events may be cheaper to collect. Their relative cost is unmeasured. [RFC 9605 §6.2](https://datatracker.ietf.org/doc/html/rfc9605#section-6.2) explains how decryption can succeed while decoding fails. Even successful decoding cannot certify final scale or the visible symbol. For X01 and X02, R01, R04 and R05 should account for observer cost and validate coverage and reading accuracy. Revisit if a simpler proxy matches independent output checks or the observer changes playback, misses content or requires unsafe collection. No capture of real lessons or threshold change authorized.

Clarified 16 December 2026. F04 already defines the original join, source edit and moderator request clocks. D011 defines how to recognize the visible edit. Privacy requires separate evidence starting at the first protected publication.

## D012 · R01.L1 accepted · 16 December 2026

The maintainer reported that [R01.L1](notes/R01.L1.md) passed independent review and accepted D011 as the research method. Keep the independent output check because a decoded frame can still display the wrong symbol. Validate surface coverage, timing error, observer overhead and reading accuracy by script against blinded human judgments before relying on it. Protect diagnostics and verify first-frame privacy separately. Reopen the affected observation if coverage or scoring fails. Browser support and feasibility remain unverified.

## D013 · Shared latency and feature requirements · 16 December 2026

The maintainer requires [latency budgets and feature comparisons](MEASUREMENT.md) across applicable tracks and joint reviews. A single end-to-end average can conceal setup, a missed reference or work shifted to a client. Separate six timelines, report meaningful tails and failures, compare controlled feature pairs and carry costs and limits into developer documentation. More instrumentation and matched runs add cost. Check observer effects and keep unresolved estimates visible.

Investigate standard meetings, strict private classrooms and authorized production as separate candidate contracts. Keep WebRTC transport protection mandatory everywhere. A different trust boundary disqualifies an equivalent comparison. Private sessions retain mandatory frame protection and cannot downgrade. The 250 ms and 5 ms questions are exploratory. Keep F04’s existing thresholds provisional pending independent calibration. Revisit definitions if the timing precision, matching or threat model fails. No queue change, product choice, experiment or spending approved.

## D014 · Evidence of the media key transition · 16 December 2026

Accepted as research methodology under D015. Originally proposed in [R02.L1](notes/R02.L1.md), refining D005 and F04. Link the device admission, accepted roster change, local key derivation, actual safe switch or verified stop at each potential publisher, and independent receiver evidence. Keep first independent decode and D011 visible output as separate recovery milestones. A Commit receipt, local exporter success or incremented epoch is easier to observe. [RFC 9420 §14](https://www.rfc-editor.org/rfc/rfc9420.html#section-14) describes conflicting changes and [RFC 9605 §6.2](https://www.rfc-editor.org/rfc/rfc9605.html#section-6.2) explains the resulting need to check media timing separately.

For X01 and X02, disclose unverified publishers, pending exposure, telemetry costs and lost eligible output. Never log secrets. A partition can leave completion unbounded. Revisit if a simpler signal establishes equivalent evidence through crashes and isolation, or the assumed endpoint trust fails. No key management protocol, timeout or budget has been selected.

## D015 · R02.L1 and D014 accepted · 16 December 2026

The maintainer reported that [R02.L1](notes/R02.L1.md) passed independent review and accepted D014 as methodology. A local key export alone cannot establish what a remote publisher used. Preserve the separate observations and the original F04 clocks. Verify credential binding, endpoint integrity, view agreement, insider attribution, isolation, replay, erasure, restart safety and sender evidence before relying on the design. Trust, browser support, cost and implementation remain open. Reopen the earliest failed assumption if the evidence contradicts exclusion.

## D016 · Performance and comparison scope · 16 December 2026

The maintainer extended D013 with [precise latency definitions, exploratory p95 questions and candidate comparisons](MEASUREMENT.md). Require directional observations and matched events. Keep favorable regional paths distinct from the F04 matrix. Preserve the original thresholds, calibration requirements and full classroom score. A separate encrypted editor, board or slide representation may trade local rendering speed for greater disclosure and state management. Evaluate it separately from arbitrary video and keep arbitrary screen sharing available.

Require the strongest defensible tuned competitor and a simpler control under equivalent guarantees, material benefit, failure criteria and complete operating costs. Revisit a comparison if a stronger baseline, different trust boundary or unresolved measurement error would change the conclusion. No new stage, queue change, performance promise, implementation or expenditure.

## D017 · Separate rights for synchronized content · 16 December 2026

Accepted under D018 as research methodology following [R09.L1](notes/R09.L1.md). Scope consent, device authorization, key eligibility, delivery and withdrawal to each approved representation. Keeping only ordinary encrypted video is the simpler alternative when source authorization or benefits are uncertain. Pinned CodeMirror source shows that a serialized update can include inserted text. A classroom-wide secret with a public purpose label cannot restrict decryption to a subset who all share that secret.

Apply D014 evidence per affected scope. A whole-admission completion claim must cover every required route, object and publisher. Report media results separately, preserve F04 clocks and treat prior copies as a residual risk. Separate audiences add key distribution, storage, client work, failure handling and renewal cost. X01 must check device replacement and stale readers, X02 must score representations separately and X03 must verify every new recipient. Revisit if consent cannot follow the object, safe withdrawal cannot be established or the benefit is immaterial against a simpler matched alternative. No editor protocol, watermark or access product selected.

## D018 · R09.L1 and D017 accepted with refinements · 16 December 2026

The maintainer reported that [R09.L1](notes/R09.L1.md) passed independent review and accepted D017 as methodology. Keep D014 evidence per scope. Distinguish continuing readers, the final reader and fresh restart. A quiet channel can reflect loss or idleness. Require affirmative authority, enforcement and writer evidence. Record verified suspension separately from tested decryption outcomes. Recheck after isolation and restart. How to enforce this on actual devices remains open.

For synchronized editors retain both [signed presentation offset and independent causal delay](MEASUREMENT.md#two-required-editor-clocks). Delaying the instructor display can improve the offset without helping the student. Calibrate independent criteria for both and guard instructor responsiveness. The additional observations impose clock and instrumentation costs. Revisit if either observation or the authorized audience cannot be established. X01–X03 retain the existing privacy, quality, comparison and no-downgrade rules. No new numerical gate or architecture was adopted.

## D019 · Classroom allocation evidence · 16 December 2026

Originally proposed for review in [R04.L1](notes/R04.L1.md). Accepted as methodology under D020. Compare task-aware allocation against tuned ordinary adaptation and a simple fixed priority or pinned-view policy. Follow an eligible student from the capacity change through sustained correct recovery. Record the actual protected targets, offered load, dependency and switching events, queue age, sender and receiver pressure, intelligible words, critical edits, required camera output and signed speech-to-edit timing. Verify the other students too. A rate estimate or decoded frame alone cannot establish a usable minute.

[RFC 9605 §6.1](https://www.rfc-editor.org/rfc/rfc9605.html#section-6.1) constrains selective encrypted forwarding. A refresh can restore decoding while adding load. Extra encodings, intent signals and observation can consume client resources or expose metadata. For X01 and X02 preserve F04, D011, D013, D014 and D016–D018, separate representation scores and both editor clocks. Reject added complexity if simpler controls match outcomes or the gain depends on weaker privacy, missed service or shifted costs. No intent classifier, priority order, codec or threshold selected.

## D020 · R04.L1 review and the boundary of the engine · 16 December 2026

The maintainer accepted [R04.L1](notes/R04.L1.md) and D019 as research methodology following independent review. The allocations remain hypotheses. Clarifying D001 and the [study §§2–3](references/Gophair_Research_Plan.md), Gophair is a general-purpose, open-source, Go-native real-time communication and broadcasting engine under investigation. Softiq supplies the primary reference application and workload. Keep its vocabulary, entities and business rules outside the core. D021–D022 and teaching priorities throughout earlier notes apply to that application only.

Investigate reusable mechanisms with validated initialization defaults, room creation policies and safe, bounded changes where justified. Keep transport security, cryptographic correctness, authorization, memory safety and established session guarantees invariant. [Policy research](POLICY.md) applies across all nine tracks. Compare fixed behavior with presets and specialized strategies. Extra configuration must justify validation, update, memory and support costs. Revisit any proposed option that cannot preserve those guarantees or lacks a distinct use case. No public API or runtime model selected.

## D021 · Softiq programming lessons under congestion · 16 December 2026

Maintainer reference policy for [R04.L1](notes/R04.L1.md). When all three streams cannot fit, preserve intelligible speech and readable teaching content wherever possible. Reduce optional instructor camera quality first, then temporarily suspend that delivery only for affected receivers if necessary. Keep other receivers independent. Restore when sustainable capacity and a safe switch permit. Count suspension as degraded service. A required camera view is governed by D022.

Compare with retaining the camera and reducing another track. Missing facial cues and recovery bursts may hurt learning. Reassess the policy with per-student evidence, especially where the camera conveys the task. R03–R05 must report graceful degradation separately. The original [F04](notes/F04.md) camera obligation and X02 denominator stand.

## D022 · Softiq required view · 16 December 2026

Maintainer reference policy. The instructor selects the required screen, camera, whiteboard, presentation or other supported surface. Distinguish required, secondary and optional output. Local pins and subscription preferences may influence permitted optional content only. This preserves a common task at the cost of some local choice. Authorization, privacy, accessibility, device and capacity limits still apply. Report unavailable required output as degraded or failed. Never infer a grant from selection.

R01, R03–R05, R08 and R09 must investigate [live changes](POLICY.md#changing-a-required-view) against a simpler fixed view. Revisit the transition method on stale delivery, disclosure, inaccessible content or avoidable interruption. Keep X01 and X03 audience checks. This decision does not change the fixed F04 schedule.

## D023 · Project-wide competitive claims · 16 December 2026

Maintainer decision following [R04.L1](notes/R04.L1.md). Pursue quality-preserving superiority first. The acceptable loss remains undecided. One percentage point is a sensitivity case only. Aggregate usable minutes can hide repeated harm to one receiver. Require the [individual evidence and three outcomes](MEASUREMENT.md#individual-harm-and-competitive-claims) in every applicable comparison. More granular evidence costs instrumentation and independent runs. An explicitly labeled cost tradeoff requires separately calibrated and accepted tolerances and individual floors with equivalent security. Reject unacceptable regressions and withhold claims on insufficient evidence. Preserve F04 and X01–X03 until an independently calibrated successor is accepted.

## D024 · Evidence for independent forwarding · 16 December 2026

Originally proposed in [R03.L1](notes/R03.L1.md) and accepted as methodology under D025. Trace a protected fragment and all owners through fan-out, discard, repair, withdrawal and last release. Require separate evidence of final authorized handoff, retained storage and useful output for the constrained receiver and healthy peers. A channel can still yield buffered work after close. A [Go Unix send path](https://github.com/golang/go/blob/go1.24.0/src/internal/poll/fd_unix.go#L444-L468) can wait under a shared descriptor lock. Queue separation alone cannot certify isolation.

Compare independent copies and simple bounded execution with sharing and alternative scheduling under equivalent protection and pacing. Include update, retention, contention, observation and client costs. For X01 withhold cutoff if stale work can still submit. For X02 require individual outcomes and full-service evidence under D023. For X03 recheck each new destination’s authority. Revisit on different ownership or completion contracts, unsafe reuse, missed deadlines, cross-receiver harm or no material benefit. No concurrency or buffer design selected.

## D025 · Forwarding review and repair refinements · 16 December 2026

The maintainer accepted [R03.L1](notes/R03.L1.md) and D024 as research methodology after independent review. The review verified [POLICY.md](POLICY.md) and D020–D023. Preserve four distinct scopes. Engine invariants constrain all configurations. Developers choose supported policies within them. Softiq supplies business decisions and the primary workload. Project-wide comparison and claim rules govern the evidence. All four arithmetic rows were independently checked under their assumptions. None establishes measured performance or supported capacity.

Carry two refinements into R03, R05, X01 and X02. Verify missing-packet identity across rollover, reordering, delayed feedback, source switches and receiver replacement. A matching 16-bit number alone is insufficient. Distinguish original presentation, future decoder usefulness, authorization cutoff and maximum safe retention. [RFC 8834 §6.1](https://www.rfc-editor.org/rfc/rfc8834.html#section-6.1) supports considering decoder state. Reject ambiguous delivery and preserve all original clocks. Additional mapping and reference tracking cost memory and may disclose metadata. Reassess if a simpler bounded approach gives equivalent verified outcomes. No algorithm selected.

## D026 · Evidence of useful recovery · 16 December 2026

Originally proposed in [R05.L1](notes/R05.L1.md) and accepted under D027. Follow a verified original gap through extended output identity, repair or refusal, decoder action and useful presentation. Report on-time completion, late display and benefit to future references separately. Preserve misses and the original clocks. [RFC 8834 §6.1](https://www.rfc-editor.org/rfc/rfc8834.html#section-6.1) recognizes decoder repair value. A [pinned receive path](https://github.com/webrtc-mirror/webrtc/blob/3710345e71ad3a7c1f4ed4efef152fd4fc24869a/video/frame_decode_timing.cc#L32-L62) can also skip late work. Feedback alone cannot establish either outcome.

Compare with ordinary bounded repair, omission where permitted and current refresh. Include feedback, discarded work, privacy, receiver observation cost, fresh speech and harm to other destinations. X01 must reject ambiguous or unauthorized recovery through the last send. X02 must show actual useful output under D023. X03 keeps production recipients separate. Revisit if instrumentation changes timing materially, decoder evidence is inaccessible, or simpler controls match the gain. No algorithm, threshold or browser support claim.

## D027 · Recovery review and decoder evidence · 16 December 2026

The maintainer accepted [R05.L1](notes/R05.L1.md) and D026 as research methodology following independent review of the arithmetic, timing, standards, pinned observations and repository consistency. Retain the original hypothetical assumptions. No measurements or capacity claims follow.

Independent inspection of the [WebRTC receive path](notes/R05.L1.md#what-frame-history-can-establish) confirms that extraction can update internal history before submission and a subsequent decode can fail. Require the [eight recovery observations](MEASUREMENT.md#recovery-attribution) across applicable tracks and X01–X03. A history flag or aggregate counter is cheaper to observe but insufficient for per-frame success. Account for observation cost, asynchronous attribution and missing evidence. Revisit the instrumentation if it alters timing or the implementation changes. Preserve D011 validation and all original scoring clocks. No WebRTC defect inferred.

## D028 · Evidence for room operations · 16 December 2026

Proposed for independent review in [R08.L1](notes/R08.L1.md). Separate the logical command, each attempt, authoritative outcome, effective enforcement, verified endpoint behavior, event consumption and resource release. Bind evidence to the session, current authority, admission, generations and revisions. Preserve the original clock and explicitly report unknown outcomes through failure and restart. A [Go HTTP shutdown](https://pkg.go.dev/net/http#Server.Shutdown) does not wait for hijacked connections. A local completion flag or a single delivery receipt cannot establish the whole operation.

Compare embedded and standalone operation under equivalent durability, security and workload promises. Contrast simpler local ownership with stronger recovery mechanisms only for claims they can both support. Include retained history, queue capacity, reconciliation and operational cost. X01 retains P, D and K for exact targets. X02 counts duplicate sessions, unknown intervals and interrupted service honestly. X03 requires explicit processor grants and cleanup evidence. Revisit on conflicting authority, stale effects, missing proofs, disproportionate observation cost or a simpler equivalent control. No API, store, lock, actor, consensus or deployment decision.

## Adding a decision

Give each entry an ID, date, scope, status, linked note, alternatives, evidence, rationale, tradeoff, impact on other tracks and condition to revisit. Attribute user decisions separately from proposals. If replaced, keep the old entry and add the successor’s ID.
