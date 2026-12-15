<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/logo-panel.svg">
    <img src="../assets/gophair-logo.png" width="340" alt="Gophair">
  </picture>
</p>

# Gophair · Architecture and research plan

Design proposal 0.1 · 15 December 2026 · Pre-implementation study

[Project overview](../README.md) · [PDF edition](Gophair_Research_Plan.pdf) · [Research tracks](../MAP.md) · [Artwork credit](../BRAND.md)

## 01  A Go engine for private live classes

Start with a hard, measurable problem. Can a student on a weak connection hear the instructor and read a code editor while the media server cannot see either?

> Run a comparative prototype once you have defined the baseline, browser feasibility study and threat model. This study contains no implementation, measured results or production security claims.

### What would justify building it?

LiveKit already combines a Go media server with client encryption support. Ion and inLive already expose embeddable Go forwarding libraries. The case for another project rests on better outcomes under a specific workload. [1–6, 36]

| Goal | First candidate | Evidence required |
| --- | --- | --- |
| Efficiency | Send speech and a legible screen before spending bandwidth on face video. | Lower cost per usable student-hour with matched quality and privacy. |
| Security | Keep private media keys on verified devices. Change keys as membership changes. | Independent review, interoperability traces and removal tests across reconnects. |
| Scale | Start with one server. Relay one copy of each requested layer per remote region when justified. | Measured saturation curves, cross-region bytes and recovery under failure. |
| Integration | One Go module, one optional service binary and a browser SDK. | An outside developer runs the same lesson in both deployment modes. |
| Broadcasting | Offer a separate event mode with a disclosed media processor. | Explicit trust change, measured audience delay and tested playback restrictions. |

### How to use this plan

Pages 2–4 define ownership and trust. Pages 5–8 specify admission, encryption and media handling. Pages 9–11 cover quality, distribution and recording. Pages 12–15 define comparisons, costs and experiments. Pages 16–17 sequence the work and Softiq pilot. Page 18 tests a specific improvement to encrypted joins. Pages 19–20 link to the technical evidence.

All numbers below are proposed experimental settings or worked examples. Record actual results with their configuration and uncertainty before changing project claims.

## 02  One engine, two execution paths

The host decides who belongs in a lesson. The room owner decides which actions are allowed. The media router delivers packets under those decisions.

```mermaid
flowchart TD
    A["Host application · Enrollment and identity"]
    B["Go API or service · Rights and session grants"]
    C["Room owner · Commands and revisions"]
    D["Instructor device · Encode and encrypt"]
    E["Go media router · Forward encrypted frames"]
    F["Student devices · Decrypt and render"]
    A --> B
    B --> C
    C --> E
    D --> E
    E --> F
```

Commands flow from the host to the room owner. Media flows between devices through the router. A room owner publishes a versioned routing snapshot to the media router. The browser joins both paths. The host API never proxies individual audio or video packets.

| Boundary | Owns | Must stay outside |
| --- | --- | --- |
| Host application | Accounts, enrollment, instructor rights, billing, lesson schedule and attendance policy. | Packet processing and device media keys. |
| Room owner | One ordered stream of room changes, permission checks, track grants and revision numbers. | Video bytes, slow callbacks and remote calls in the packet loop. |
| Media router (SFU) | Selective forwarding, bandwidth feedback, retransmission and pacing per receiver. | Database queries, frame decryption in private rooms and course rules. |
| Client SDK | Capture, device consent, encoding, membership verification, encryption and playback. | Authority to assign itself roles. |
| Optional workers | Produced-event recording, composition, transcoding and publishing to a CDN. | Any automatic access to private calls. |

### Deployment decision

Run the same core inside a Go process or behind a standalone service. Start with embedded mode for local development. Prefer an isolated process for the first Softiq pilot so API restarts and media CPU spikes have separate failure boundaries. Test both under identical traffic before committing to an operations model.

## 03  What to build from scratch

Own the media-routing decisions, concurrency model, session semantics and quality tests. Reuse established protocol and cryptography implementations underneath them.

| Proposed location | Responsibility and allowed inputs | Acceptance test |
| --- | --- | --- |
| rtc/ and cmd/rtcd | Public Go facade and optional binary. Compose the same engine. Expose context cancellation, typed errors and shutdown. | The same contract tests pass against embedded and service modes. |
| internal/room | Pure transitions for grants, roles, tracks and lifecycle. Commands carry identity, expected revision and operation ID. | Replaying a committed log yields the same room revision and grants. |
| internal/signal | Versioned WebSocket messages, negotiation, snapshots, resume and error mapping. | Duplicate and stale commands cannot grant additional privileges. |
| internal/transport | Pion adapter for ICE, DTLS, SRTP and RTP/RTCP. Keep library types behind this boundary. [1, 13, 23–24] | Direct and relayed calls work. Cleanup releases ports and buffers. |
| internal/router | Track indexes, immutable data, route publication, rewrite state and bounded subscriber queues. | A stalled student cannot block the rest of the class. |
| internal/adapt | Per-receiver budget, visibility, priority and safe switching. Consume network observations and track descriptors. | Deterministic replay of the same trace yields the same selections. |
| sdk/web | TypeScript capture, consent, E2EE, device verification, playback, stats and reconnect. | Two real browser engines exchange protected audio and screen frames. |
| workers/ and lab/ | Separate recording and distribution jobs. Maintain a protocol-neutral load harness, test clips and failure traces. | The base binary runs without a recorder, CDN, database or transcoder. |

> Dependency rule. Public adapters call the engine. The room owner publishes decisions. The router consumes them. Workers subscribe through explicit grants. The packet path never imports the host application.

If “from scratch” includes replacing Pion, keep that as a later research branch. First attribute a measured bottleneck to a precise component. Compare against the same interoperability suite before replacing it. Never implement new cryptographic primitives for this project.

## 04  Choose who can see the lesson

Make the trust model part of the room contract. A participant should see what can happen to their media before they turn on a microphone or share a screen.

```mermaid
flowchart TD
    A["Publisher device · Camera, screen, audio"]
    B["Private room · Keys on member devices"]
    C["Produced event · Processor authorized"]
    D["Encrypted forwarding · SFU and regional relays"]
    E["Mix and transcode · Isolated media worker"]
    F["Verified clients · Decrypt on device"]
    G["Protected playback · HLS, CDN, recordings"]
    A --> B
    A --> C
    B --> D
    C --> E
    D --> F
    E --> G
```

| Property | Private classroom | Produced broadcast |
| --- | --- | --- |
| Plaintext access | Verified member devices. The SFU sees routing metadata and ciphertext. | Authorized production worker and playback endpoints. Declare any other processors. |
| Recording | No platform plaintext recording. A member can still capture their own display. | Composite, individual tracks or archive by policy. Check consent before publishing. |
| Audience growth | Extend encrypted forwarding. Cap admissions when the verified limit is reached. | Add a CDN for delayed viewers when the cost and latency tests favor it. |
| Protection claim | Media E2EE within the stated client and identity trust assumptions. [13–17] | Transport and playback protection. The processor can read content. |

> Privacy is immutable for a session. If an instructor wants to broadcast a private class, create a separate event and obtain an explicit opt-in from every person whose media would cross over. Never trigger this from a load threshold.

Explore publisher-encrypted objects over untrusted caches only after validating keys, revocation and playback. Media over QUIC remains experimental. [33]

## 05  What a stolen link should allow

A forwarded lesson URL should open a sign-in page. Only an eligible account on an admitted device should receive current media keys. A legitimate viewer can still film or redistribute the lesson.

| Risk | Proposed control | Test and residual risk |
| --- | --- | --- |
| Forwarded invite | Recheck enrollment at join. Issue a short-lived, single-use grant scoped to tenant, room, role, session and device proof. | Redeem twice and on a second device in a local fixture. Only one valid redemption may succeed. |
| Account sharing | Configurable concurrent-device leases. Support a controlled handoff and clear revocation UI. | Test two tabs, device replacement and network changes. A willing account owner can still cooperate. |
| Stolen session | Use a vetted proof-of-possession scheme where feasible. Bind resumption to fresh authorization. Rotate or revoke leases. | A copied bearer token alone should fail on a different key. Compromised clients remain a risk. |
| Untrusted relay | Verify device credentials and membership on clients. Authenticate frames and reject stale epochs. [14–16] | An unauthorized relay cannot decrypt a synthetic test clip. Routing metadata and timing remain visible. |
| Malicious viewer | Show a rotating pseudonymous session mark. Keep the mapping restricted and time-limited. [34] | Measure readability and false attribution. A client overlay is removable. Never treat it as conclusive proof. |
| Private CDN links | In produced mode, restrict the origin and protect playlists, segments and key or license requests. [25–27] | Verify expiry and access at each layer. Previously received clear media cannot be withdrawn. |
| Compromised web app | Treat the delivered SDK and identity authority as trusted. Isolate scripts, pin builds and review releases. | A malicious client build can read decrypted media. Investigate independently verifiable clients for stronger assurance. |

### What the product can promise

Limit access, revoke future delivery and investigate leaks. A camera pointed at a screen defeats any absolute copying guarantee. Stronger forensic marking and DRM are separate production experiments with cost, privacy and client-compatibility tradeoffs. E2EE alone provides neither.

## 06  A removal has two completion times

Stopping traffic and excluding a device from future media keys are distinct operations. Report both to moderators. Suspend private media when a safe transition cannot be confirmed.

```mermaid
flowchart TD
    A["Remove device · Revoke room access"]
    B["Block delivery · Flush and fence queues"]
    C["Change membership · Commit new MLS epoch"]
    F["Report status · Complete or suspended"]
    E["Resume if verified · New key and keyframe"]
    D["Verify convergence · Exclude stale devices"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

### Candidate protocol stack

Use WebRTC DTLS-SRTP per hop. An epoch is one version of the group’s key state. Evaluate SFrame for encrypting encoded media at endpoints and MLS for authenticated group changes. The Go server relays opaque group messages. Client devices validate the roster against trusted credentials and an independently verifiable instructor identity. [13–17]

| Test | Required behavior | Measure or reject |
| --- | --- | --- |
| Join and remove | A new device cannot decrypt earlier epochs. On removal, pause senders, fence old routes, change epoch and emit a fresh keyframe. | Track permission cutoff and verified key change independently. Reject any successful post-change decryption by the removed device. |
| Restart and loss | Use library-managed unique key and counter state. After state loss, obtain a fresh safe context. Bound replay windows. | Run RFC vectors, duplicate delivery, reordered frames and crash recovery. Reject nonce reuse or stale playback. |
| Sender identity | SFrame alone lacks per-sender authentication against insiders. Evaluate reviewed sender-authentication designs if that threat is in scope. [14] | Do not advertise cryptographic proof of instructor origin based on a symmetric group secret. |
| Join bursts | Measure MLS commit cost and client CPU for 10, 100 and 500 devices. Separate room permissions from membership. | Record pauses and keyframe bursts. Cap group size if continuous membership changes disrupt speech. |

A signaled removal alone cannot force a partitioned sender to learn about the change. Use expiring authorization and fail closed on stale state. Require independent protocol review before real private lessons. Chat, files and whiteboard events need separate protection.

## 07  One authority for room state

A student dropping Wi-Fi during a promotion should not end up with two microphones, a second identity or attendance counted twice.

### Proposed state machines

A room moves from scheduled to open, live, draining and ended. A device moves from pending to admitted, connected, reconnecting and closed. Its voice role moves independently from listener to invited, speaker and listener. Removing a device overrides every pending invitation.

| Command | What the room owner commits | Failure and recovery |
| --- | --- | --- |
| Admit device | Validate the host grant and verified device. Atomically consume the grant. Bind a unique connection generation. | Reject expired or reused grants. A retry with the same operation ID gets the committed outcome without a second session. |
| Publish track | Verify allowed source, current connection, role and quota. Record a track ID and publish a new routing snapshot. | A user labeling a video as a screen is insufficient proof of physical source. A denied source receives no route. |
| Invite speaker | Require moderator authority, an expiring invitation and acceptance by the target. Request local consent before publishing. | Reject stale acceptance if the room ended or the student lost access. Permission never opens a microphone by itself. |
| Resume | Recheck eligibility. Replace the old connection generation. Recover the current roster and key state before resuming media. | Reject old commands. Drop queued packets from a stale generation. If state is uncertain, require a fresh join. |
| End room | Fence new joins and publishing. Shut down tracks, release device leases, finalize jobs and emit a terminal revision. | Retry cleanup idempotently. Preserve failed jobs for investigation. A stale owner cannot reopen a closed room. |

### Delivery and persistence

Every command carries tenant, room, operation ID and expected revision. Derive actor identity from authenticated context. For durable mode, commit the change and an event outbox in one transaction. Consumers deduplicate by event ID and request a snapshot on a gap. [28–30]

The embedded in-memory profile can lose state on restart. Force a new session generation and new admission on recovery. Use durable storage when attendance or cross-restart revocation is promised. Store presence intervals as evidence of connection, with explicit gaps for uncertainty.

## 08  Keep slow viewers off the hot path

A selective forwarding unit chooses which encoded streams each receiver gets. It should handle a blocked receiver locally while healthy receivers keep getting fresh media.

```mermaid
flowchart TD
    A["Receive · ICE and DTLS-SRTP"]
    B["Check and classify · Track, source and layer"]
    C["Share payload · Immutable frame bytes"]
    D["Receiver 1 · Screen and audio"]
    E["Receiver 2 · Audio only"]
    F["Receiver 3 · Screen, audio and camera"]
    G["Pace and protect · Independent queue"]
    H["Pace and protect · Independent queue"]
    I["Pace and protect · Independent queue"]
    A --> B
    B --> C
    C --> D
    C --> E
    C --> F
    D --> G
    E --> H
    F --> I
```

### Candidate packet design

Terminate transport encryption at the SFU. Check packet bounds and source ownership. Preserve the encrypted media payload. Share references where safe, but maintain separate sequence, timestamp, pacing, transport feedback and SRTP state for each outgoing connection. [9, 13–14]

| Experiment | Compare | Reject the candidate when |
| --- | --- | --- |
| Fan-out | Copy per receiver versus immutable shared payload and per-receiver headers. Include Pion buffer lifetimes. | A buffer can be reused while still referenced, data races appear or retained memory grows. |
| Scheduling | One sender loop per connection versus a fixed set of sharded pacers. Keep socket and feedback settings equal. | Tail latency or audio gaps increase at the same load. Report CPU and queue age along with throughput. |
| Repair | Bounded retransmit cache by time and bytes. Compare local NACK repair and keyframe request coalescing. | Old repairs displace fresh speech, keyframe bursts saturate uplink or cache limits are exceeded. |
| Overload | Bound queues by bytes and age. Drop expendable video first, preserve decodable dependencies and protect audio. | One slow viewer delays healthy receivers. Reject new joins before existing audio becomes unstable. |

Profile allocation rate, heap retention, CPU, locks and scheduler delay. Compare a room-wide lock with a single writer publishing immutable routing tables. Use Go profiles to check whether fewer allocations per packet improve the whole lesson. [31]

## 09  Can students still read the code?

Compare a general video allocator with a teaching-aware allocator. A clear, current editor and intelligible voice matter more than a smooth instructor thumbnail during a coding lesson.

### Experiment A  /  Same content and same network

Capture a deterministic lesson with spoken timestamps, a 1080p editor at two font sizes, slides, scrolls and a moving demo. Render a fixed viewport on each receiver. Include Latin code, Arabic lesson text and punctuation that changes meaning. Use synthetic material with a known transcript.

| Variant | Policy | Question |
| --- | --- | --- |
| Reference | Run the same lesson with a documented LiveKit configuration. Also test a basic priority-neutral allocator in our router. | How much improvement comes from tuning alone? |
| Speech first | Reserve audio and repair headroom. Reduce or pause hidden cameras. Prioritize the pinned screen when visible. | Does the student hear more complete sentences without a stale screen? |
| Content aware | Try browser text or detail hints, preserve resolution on static code, then raise frame rate during motion. Compare hysteresis windows. [18–20] | Are fewer characters wrong at equal delivered bytes? Does scrolling recover quickly? |
| Layer strategy | Compare a single encode, simulcast and supported scalable video modes. Benchmark sender CPU and uplink too. | Does server efficiency push unacceptable cost onto the instructor laptop? |
| Optional IDE track | Send opt-in editor snapshots and deltas over a separately encrypted channel with explicit file allowlists. Keep ordinary screen share usable. | Can weak connections stay usable? What new code or secret exposure does this introduce? |

### How to score a lesson

At fixed timestamps, compare the displayed crop against known text using character error rate, including punctuation. Measure time until each edit appears correctly. Include a blinded human check on a fixed sample to calibrate OCR, especially for Arabic. Score camera motion separately.

For audio, use a prerecorded phrase set, rendered gap duration and blinded word recognition. A silent, frozen or unreadable minute still counts in the denominator. Publish each metric beside the combined usable-minute score so a regression cannot hide behind an average.

> Reject a bandwidth saving that comes from showing stale code. For the IDE experiment, count every byte of the extra channel and require an explicit opt-in before publishing source text.

## 10  When should a room span servers?

A regional relay can reduce traffic across an expensive link. It adds a hop and a failure mode. It cannot eliminate the last copy sent to each viewer.

```mermaid
flowchart TD
    A["Publisher region · One upstream per chosen layer"]
    B["Local subscribers · Direct WebRTC"]
    C["Remote SFU A · Only requested layers"]
    D["Remote SFU B · Only requested layers"]
    E["Local audience · Encrypted media"]
    F["Audience A · Local repair cache"]
    G["Audience B · Local repair cache"]
    A --> B
    A --> C
    A --> D
    B --> E
    C --> F
    D --> G
```

### Compare three topologies

| Topology | Reason to test | Decision condition |
| --- | --- | --- |
| One SFU | Simplest ownership, fewest hops. Establish the first saturation curve and leave operating headroom. [4] | Keep this while a single node meets the room target within CPU, bandwidth and latency limits. |
| Regional SFUs | Replicate only requested layers. Aggregate downstream feedback and repair near receivers. Study mediasoup and Jitsi designs. [7–8] | Choose after counting extra hop delay, cross-region fees, secondary nodes and traffic during failover. |
| Produced CDN | Encode a small ladder of renditions. Distribute cacheable segments. Keep interactive publishers on WebRTC. [11–12, 25] | Use only for an explicitly produced event where playback delay fits and total cost beats direct delivery. |

### A partition must have a defined outcome

One authority owns a room generation. Give remote routers short-lived route leases with monotonically increasing ownership terms. On leadership loss, stop accepting changes, expire stale routes and reauthorize after recovery. If coordinator quorum is unavailable, private rooms fail closed when leases expire.

Benchmark two distant regions at 10%, 50% and 90% remote viewers. Disconnect a relay in a controlled test. Measure recovery time, duplicate media, authorization convergence and the upstream keyframe burst. A healthy conference must never lose its privacy label during fallback.

## 11  A broadcast is a different contract

Delayed viewers and live speakers have different clocks. Changing roles requires an intentional jump in playback, a permission check and a single active audio source. [12]

```mermaid
flowchart TD
    A["Watch delayed HLS · Request to speak"]
    B["Prepare WebRTC · Permission and preview"]
    C["Cut over to live · Mute delayed player"]
    F["Return to HLS · Mark the timeline jump"]
    E["Stop publishing · Revoke and drain"]
    D["Start speaking · Explicit mic consent"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

### Handoff protocol for a produced event

Keep HLS playing while the muted live connection prepares. Show the viewer that joining will skip to live. Switch audio only after a decodable live frame arrives. If setup fails, retain the existing player and discard the pending invitation. On return, show the time difference and prevent a repeated echo of the student’s own question.

| Worker | Compare | Required failure behavior |
| --- | --- | --- |
| Recording | Individual encoded tracks with timestamps versus a synchronized composite. Measure A/V drift, CPU and repair effort. | Write a recoverable manifest, mark missing intervals and finalize once. Recording failure must leave the lesson running. |
| Transcoding | Passthrough when codecs and containers match. Compare software and hardware encoders for the same quality ladder. | Bound jobs by resource budgets. On exhaustion, reduce optional renditions or reject the job visibly. |
| Packaging | Test segment duration, keyframe alignment, startup delay, rebuffering and CDN cache hits. [5, 11, 25] | Restrict origin access. Protect manifests, media and licenses. Refuse new playback when entitlements lapse. |
| External outputs | Explicit recording, RTMP export or captioning destinations with per-job scope and retention. | No private-room subscriptions. Require visible status, approved destinations, audit events and a stop path. |

Set a separate trust label for any recorder that joins as an endpoint. The first private profile excludes it entirely. Provider-independent DRM, forensic marking, mobile playback and platform licensing require independent validation before making support promises.

## 12  Pick a fair opponent for each claim

Use a complete platform for product comparisons and a forwarding library for packet tests. A faster routing loop alone says little about the experience of joining a live class.

| Reference | Study this part | Comparison boundary |
| --- | --- | --- |
| Pion, Ion, inLive [1–2, 36] | Transport cost, Go embedding, room APIs and packet ownership. | Microbenchmarks with the same tracks and transport features. Pion alone is a component baseline. |
| LiveKit [3–6] | Main end-to-end baseline for interactive rooms, adaptive subscriptions, encryption and self-hosted operations. | Pin server and SDK versions. Match video layers, active tracks and trust model. Document any unavailable equivalent. |
| Galène [35] | Low-overhead lecture experience and operational simplicity. | Measure setup time, idle memory, conference CPU and bandwidth in comparable modes. |
| mediasoup and Jitsi [7–8] | Worker isolation, router piping and geographic relays. | Measure one congested room separately from many rooms. Include all inter-router traffic. |
| Signal and Discord [9–10] | Encrypted media forwarding, group membership and device verification. | Read design and protocol documents. Use published traces or our own fixtures. No black-box service ranking. |
| MediaMTX and LiveKit Egress [5, 11] | Stream conversion, recording and packaging. | Separate compatible-codec remuxing from actual transcoding and composition. |
| 100ms [12] | Product reference for interactive and delayed audience roles. | Compare behaviors such as audio overlap and handoff recovery. Avoid unsupported performance claims. |

### How to avoid a misleading win

Publish both default and carefully tuned configurations. Give both engines the same tuning budget. Measure complete stacks including auxiliary services. If one stack lacks the same security or delivery mode, label those rows incomparable and report them separately.

Review a pinned source revision before coding a competing feature. Trace join, subscription, packet write, retransmit and removal through each relevant project. Record file and commit links, observed behavior, issue status and a minimal reproduction. Recheck old issue reports against the pinned build.

> This is a design and documentation review. A repository-level audit and empirical rankings are still outstanding. Treat this list as the comparison set for research.

## 13  Benchmark the whole class

Start with a two-client correctness run. Scale with synthetic receivers on separate hosts and sample rendered quality with real browsers. Run only against infrastructure under your control.

| Fixture | Fixed workload | Primary observation |
| --- | --- | --- |
| A · Office hours | Two peers, audio only, then camera on and off. Repeat through a TURN relay. | Time to first rendered audio, reconnect success and relay overhead. |
| B · Seminar | 12 publishers, each receiving the other 11 audio tracks and up to four visible videos. Rotate speakers. | Speaker changes, audio gaps, visible frame rate and per-receiver bandwidth. |
| C · Code class | One instructor, one audio track, camera and 1080p screen. Sweep 10, 25, 50 and 100 students. Invite two to speak. | Text errors, edit delay, audio intelligibility, cost per usable student-hour and saturation. |
| D · Large lecture | One presenter and 100, 250, then 500 listeners. Stop at first unsafe load. Change membership in bursts. | Roster convergence, rekey latency, CPU, control traffic and keyframe bursts. |
| E · Produced event | One presenter and up to four live speakers. Sweep 100 to 5,000 delayed viewers only after budgeting the test. | Playback delay, stall ratio, CDN bytes, recording drift and role transitions. |

### Network and machine matrix

Begin on a fixed Linux host with 4 dedicated vCPUs, 8 GiB RAM and a measured NIC ceiling. Pin CPU model, kernel, Go toolchain, container limits, browsers, codecs, bitrate caps and spatial layers. Keep generators off the server. Record sender device and decoder utilization.

Start with 30 ms round trip and no injected loss. Then test 100 ms with 1% loss and 1.5 Mbps down, followed by 180 ms with 3% loss and 600 kbps down. Run a separate burst-loss trace and a bandwidth step from 3 Mbps to 600 kbps and back. Test direct and forced relay paths. [21–24, 32]

### Run discipline

Use synchronized clocks with measured error or compare on one device. Use identical inputs, warm up for two minutes, measure for ten and randomize paired run order. Start with five independent pairs per condition. Increase repeats when uncertainty is wide. Add a two-hour soak and a failure run for each release candidate. Store raw per-run data, failures and exact commands.

Report CPU-seconds per delivered student-minute, peak resident memory, packets per second, queue age, allocation bytes per packet and p99 forwarding latency. Record client CPU and thermal throttling. Stop the ramp at a quality failure or sustained CPU or network use above 85% for 60 seconds. Recheck the last passing load under soak.

## 14  Count the cost of a usable hour

A server that cuts its bill by starving students of useful video has failed the assignment. Count all operating costs, then divide by the time students received a usable lesson.

### Worked example  /  traffic only

At an average delivered rate of 1.5 Mbps per viewer, 100 viewers for one hour consume 67.5 decimal GB of media payload. Reducing that average to 1.0 Mbps saves 22.5 GB per class-hour. The saving matters only if the lesson remains equally usable.

| Cost item | How to calculate | Common mistake |
| --- | --- | --- |
| Payload | GB = viewers × average Mbps × hours × 0.45. For billing, replace estimates with measured per-leg bytes. | Ignoring audio, retransmissions, protocol headers or unused video. |
| Infrastructure | Sum instance-hours, job time, accelerator time, storage, operations and separately charged network legs. | Charging the same network hop twice, or treating CDN delivery as free. |
| Student outcome | Usable student-hours = sum of passing 60-second windows divided by 60. Include all admitted students, even after a failed reconnect. | Dropping failed minutes or averaging only the students still connected. |
| Decision metric | Total cost divided by usable student-hours. Publish cost per scheduled hour and join success alongside it. | Hiding rejected joins. Zero usable time is a failed run. |

### Initial thresholds to challenge in fixture C

These are proposed engineering targets for the first 50-viewer test on the 1.5 Mbps profile. Calibrate them against the baseline and blinded user feedback before freezing the comparison. Record the thresholds before evaluating the candidate.

A minute passes when rendered speech gaps total at most 0.6 seconds during active speech, sampled code character error is at most 2% and p95 update delay is at most 1.5 seconds. Include regular test edits. Treat missing text and undecoded frames as failures.

> Proposed win. At least 15% lower cost per usable student-hour, at least 99% successful joins over 500 attempts, p95 first audio within 3 seconds, and no material regression in speech, text or privacy. Require the paired 95% interval for savings to exclude zero.

Publish paired run-level bootstrap intervals. Collect more data if they span zero. Predeclare a maximum 1 percentage point drop in usable minutes or word recognition, and a 100 ms increase in p95 edit delay. Any access-control or cryptographic failure disqualifies a run.

## 15  Experiments that decide the design

Each row ends in a decision. Record the hypothesis, exact configuration, raw measurements, uncertainty and a reason to keep or discard the candidate.

| ID and area | Comparison to run | Evidence and stop rule |
| --- | --- | --- |
| R01 · Client | Browser and OS matrix for Opus, VP8 and H.264, screen text, tab audio, simulcast, encrypted transforms and packetization. [17–20] | Publish working combinations by build. Require two engine families for the initial public web claim. Block incompatible private clients. |
| R02 · Crypto | Vetted SFrame and MLS implementations, test vectors, device trust, concurrent joins, removals and offline rejoin. Study DAVE. [10, 14–16] | Reject accepted tampering, nonce reuse or decryption of new media with obsolete keys. Escalate unresolved trust questions to review. |
| R03 · Router | Copy versus shared buffers, one lock versus snapshots, individual versus sharded pacers. [1–2, 31] | Choose the simplest version inside the CPU and latency budget. Reject data races, stale sends and memory growth. |
| R04 · Quality | General allocator versus speech and screen priority. Vary hints, frame rate and visibility. [9, 18, 21–22] | Use fixture C and page 14. If existing stack tuning closes the gap, contribute the policy or SDK instead of maintaining a router. |
| R05 · Recovery | Compare repair cache lengths, keyframe request merging and supported redundancy under burst loss. [32] | Track recovery delay, bytes and intelligibility. Reject repairs that arrive too late to render. |
| R06 · Scale | Single node versus two regional SFUs. Use identical subscriptions, failure injection and role changes. [4, 7–8] | Add relays only after a measured capacity, geography or cost benefit. Enforce stale-owner expiry. |
| R07 · Broadcast | WebRTC viewers versus a produced HLS audience. Include encoder, CDN and role-transition cost. [5, 11–12, 25] | Find the price crossover by workload. No automatic downgrade from private mode. |
| R08 · Operations | Compare embedded and separate server deployments with API load, restarts, slow storage and a failed recording job. | Authorize a pilot only after showing isolation, cleanup, recovery and a tested rollback. |
| R09 · Protection | Compare device leases, signed playback and visible or forensic marks with synthetic accounts. [26–28, 34] | Document residual copying risk, privacy impact and false positives. No irreversible account penalty from a watermark alone. |

## 16  Build only what survives the tests

Work in dependency order. Each gate unlocks a specific investment. Early experiments may use existing servers and disposable research clients. Keep production code out of the first gate.

| Gate | Deliverable | Decision before advancing |
| --- | --- | --- |
| G0 · Design | Write the use cases, threat model, trust labels, room invariants, benchmark manifest and comparison rules. Set a hard test-spend cap. | Agree on a primary workload and a measurable benefit that would justify owning an SFU. |
| G1 · Feasibility | Run LiveKit and a lightweight Go baseline in an isolated lab. Test browser encryption, device removal and screen readability. R01, R02, R04. | If a tuned reference meets the goal, narrow the project to the missing layer. Resolve any uncertain cryptography before shipping. |
| G2 · Vertical slice | Two browsers, a Go router, microphone, screen share, secure join, one revocation and one reconnect. R02, R03. Test the join strategy on page 18. | Pass direct and TURN paths, room isolation, fresh keyframe after rekey, graceful shutdown and a client compatibility report. |
| G3 · Classroom | Add camera, listen-only mode, speak requests, adaptive subscriptions, reconnection and an event log. R03–R05. | Rerun fixtures A–C, compare published thresholds and profile bottlenecks. Keep the simpler architecture on a tie. |
| G4 · Pilot readiness | Independent security review, monitoring, hard limits, incident response, release artifacts and rollback rehearsal. R08–R09. | Allow a small consenting internal pilot only when critical findings are resolved and protection labels are accurate. |
| G5 · Optional scale | Use fixture D for cascading and fixture E for produced broadcasting. R06–R07. Each has an independent release decision. | Do not delay the private classroom for advanced production features. Publish separate capacity envelopes. |

### What to do in the first five work sessions

1. Freeze a fictional 50-student lesson, media tracks, roles and supported devices. 2. Draw the private-room trust boundary and list every location that can see keys or content. 3. Define the removal, resumption and stale-owner outcomes. 4. Pin the first baseline versions and choose machine, pricing and network inputs. 5. Write the pass criteria and the evidence that would make you abandon the custom router.

> Do not start with a generic plugin framework, global cluster or custom transport. The first irreversible commitment should follow a measured problem.

## 17  From an open-source lab to Softiq

Keep the core independent of courses. Softiq supplies entitlements and consumes session events. Other applications can use the same engine with different identity and policy adapters.

### Proposed pilot contract

| Operation | Softiq responsibility | Engine responsibility |
| --- | --- | --- |
| Create session | Resolve instructor and course. Store the chosen privacy profile with a unique lesson instance. | Create an idempotent room with immutable profile, capacity limits and retention policy. |
| Join or resume | Recheck enrollment and revocation. Issue a scoped grant for the verified device. | Consume the grant, check capacity, negotiate transport and confirm key readiness. |
| Invite or remove | Verify moderation rights. Show pending and complete states to instructors. | Apply room revisions, change routes, confirm removal status and report failures. |
| Close and reconcile | Merge connection intervals per student. Flag uncertain attendance for review. | Return a terminal snapshot and ordered events with stable IDs. Track worker completion separately. |

### Release and operating safeguards

Publish a quick start, protocol version policy, architecture decisions, supported browser matrix, capability limits and benchmark recipe. Review dependency licenses, codec obligations and redistribution terms before choosing the project license. Include a private security reporting channel, release provenance and a dependency inventory.

Monitor active tracks, pacing queue age, packet loss, key-change completion, join failures and cost per usable hour. Keep tokens, SDP, keys, raw media and personal labels out of logs. Limit retention and use pseudonymous test identifiers. Protect WebSocket origins, bound message sizes and rate-limit admissions and TURN usage. [23–24, 28]

Start with synthetic rooms. Then offer one opt-in lesson to a small group behind a feature flag. Keep existing sessions on their original provider. On failure, stop new admissions, end the affected session safely and offer a fresh join only to an equivalent, approved trust profile.

> Release rule. Publish a performance claim only for the tested configuration. Publish an E2EE claim only for verified clients and documented trust assumptions. If no equally private rollback exists, postpone the lesson instead of silently changing its protection.

## 18  The first readable frame after a join

When many students arrive together, a presenter may send a large screen keyframe before the new devices can decrypt it. Can the browser and router coordinate without giving the server the keys?

### Why this is worth testing

RFC 9605 section 6.2 describes the timing problem and recommends a keyframe after a sender changes keys. The experiment tests the extra value of merging requests across a crowded classroom and giving the screen priority over camera recovery. The underlying timing insight is established prior work. [14]

| Candidate | Decision at the sender | Risk to measure |
| --- | --- | --- |
| A · Reference | Use ordinary join-triggered picture loss indications and the stack’s existing suppression logic. Log the negotiated behavior. | Some early keyframes may arrive under a key unavailable to new receivers. |
| B · Key-aware | After the verified group change, request a fresh keyframe on the sender device for each subscribed video stream. | Many commits can generate expensive consecutive keyframes and displace audio. |
| C · Screen first | Merge duplicate requests within the same key epoch and layer. Prioritize the screen over camera refreshes. Sweep 0, 50 and 150 ms coalescing windows. | An overly long window can delay the first readable edit. Bound the wait and retry when the picture is still undecodable. |

### Controlled trial

Begin with 25 students already watching a mostly static editor. Admit 25 additional verified devices over 5 seconds, then repeat over 60 seconds. Replay identical key-message delays, link traces, edits and audio across candidates. Include a device removal during the burst and a sender restart in separate runs.

Measure from admission to first decrypted frame, first correctly rendered line and first audible speech. Record p50 and p95, total publisher bytes during the burst, repeated keyframes, audio gaps for existing viewers and key-change completion. Use client timestamps and synthetic identifiers. Never export key material.

> Proposed decision. Prefer C over B only if it cuts burst bytes by at least 10% while adding at most 100 ms to p95 first readable text and preserving speech quality. Never defer a removal or reuse obsolete keys to batch refresh requests.

If a browser cannot request an encoded keyframe reliably, record that limitation and test a standards-compatible receiver request. Defer the optimization on unsupported clients. The ordinary encrypted call must remain correct without it.

## 19  Implementations and trust models

Each row links to its primary source. Product documentation establishes a feature or design precedent. Only a controlled comparison can establish a performance advantage.

1. [Pion WebRTC  ·  project repository](https://github.com/pion/webrtc) — Go transport API, interoperability examples and implementation boundary.

2. [inLive SFU  ·  project repository](https://github.com/inlivedev/sfu) — Embeddable Go forwarding library and room abstraction.

3. [LiveKit  ·  server repository](https://github.com/livekit/livekit) — Go SFU built on Pion, product capabilities and deployment models.

4. [LiveKit  ·  self-hosted benchmarking](https://docs.livekit.io/transport/self-hosting/benchmark/) — Room placement constraints, load profiles and environment-specific results.

5. [LiveKit  ·  Egress service](https://docs.livekit.io/transport/self-hosting/egress/) — Self-hosted export workers, Redis queues, recording and streaming.

6. [LiveKit  ·  encryption overview](https://docs.livekit.io/transport/encryption/) — Supported end-to-end encryption scope and application key responsibility.

7. [mediasoup  ·  scalability](https://mediasoup.org/documentation/v3/scalability/) — Worker and router topology, distribution of consumers and piping.

8. [Jitsi  ·  geographical bridge cascading](https://jitsi.org/blog/jitsi-meet-now-with-geographical-bridge-cascading/) — Regional relay design precedent. Historical architecture article.

9. [Signal  ·  encrypted group calls](https://signal.org/blog/how-to-build-encrypted-group-calls/) — Forwarding decisions under changing bandwidth and end-to-end encryption.

10. [Discord  ·  DAVE protocol whitepaper](https://daveprotocol.com/) — MLS-based membership, key transitions and verification in a deployed design.

11. [MediaMTX  ·  project repository](https://github.com/bluenviron/mediamtx) — Protocol conversion, recording and playback capabilities.

12. [100ms  ·  interactive live streaming](https://www.100ms.live/docs/get-started/v2/get-started/features/live-streaming) — Real-time stage and delayed audience roles. A product precedent.

13. [RFC 8827  ·  WebRTC Security Architecture](https://www.rfc-editor.org/rfc/rfc8827.html) — Peer transport protection and its relationship to endpoint trust.

14. [RFC 9605  ·  Secure Frame](https://www.rfc-editor.org/rfc/rfc9605.html) — Frame protection, MLS integration, keyframes, replay and sender-authentication limits.

15. [RFC 9420  ·  Messaging Layer Security](https://www.rfc-editor.org/rfc/rfc9420.html) — Group commits, epochs, membership changes and key schedule.

16. [RFC 9750  ·  MLS architecture](https://www.rfc-editor.org/rfc/rfc9750.html) — Trust boundaries for authentication and delivery services.

17. [W3C  ·  WebRTC Encoded Transform](https://www.w3.org/TR/webrtc-encoded-transform/) — Frame transforms, codec packetizer expectations and browser API shape.

18. [W3C  ·  MediaStreamTrack Content Hints](https://www.w3.org/TR/mst-content-hint/) — Screen text and motion hints. Verify behavior on actual clients.

## 20  Media, measurement and operations

Recheck evolving specifications and browser behavior when pinning the test matrix. Reference numbers are stable within this revision of the plan.

19. [W3C  ·  Scalable Video Coding Extension for WebRTC](https://www.w3.org/TR/webrtc-svc/) — Scalability modes and browser configuration. Test support per codec and build.

20. [MDN  ·  getDisplayMedia](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) — Screen capture, active user choice, permissions and platform variation.

21. [W3C  ·  Identifiers for WebRTC’s Statistics API](https://www.w3.org/TR/webrtc-stats/) — Jitter, decoding, freezes and transport counters. Validate missing fields per browser.

22. [RFC 8836  ·  Congestion Control Requirements](https://www.rfc-editor.org/rfc/rfc8836.html) — Evaluation considerations for interactive media on constrained networks.

23. [RFC 8445  ·  Interactive Connectivity Establishment](https://www.rfc-editor.org/rfc/rfc8445.html) — Candidate negotiation and connectivity checks.

24. [RFC 8656  ·  Traversal Using Relays around NAT](https://www.rfc-editor.org/rfc/rfc8656.html) — Relay allocations, permissions and operational constraints.

25. [RFC 8216  ·  HTTP Live Streaming](https://www.rfc-editor.org/rfc/rfc8216.html) — Playlist, segment and encryption model for conventional HLS.

26. [AWS CloudFront  ·  private content distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-choosing-signed-urls-cookies.html) — Choosing between signed URLs and signed cookies for restricted resources.

27. [W3C  ·  Encrypted Media Extensions](https://www.w3.org/TR/encrypted-media/) — Browser playback interfaces for content decryption systems.

28. [OWASP  ·  WebSocket Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html) — Origin checks, session validation, input bounds and logging practices.

29. [LiveKit  ·  Access tokens and grants](https://docs.livekit.io/frontends/reference/tokens-grants/) — Permissions, refresh behavior and self-hosted token revocation constraints.

30. [LiveKit  ·  Webhooks and events](https://docs.livekit.io/intro/basics/rooms-participants-tracks/webhooks-events/) — Delivery retry semantics and the limits of webhook-based attendance.

31. [Go  ·  runtime/pprof](https://pkg.go.dev/runtime/pprof) — CPU, allocations, heap, goroutine, mutex and blocking profiles.

32. [Rudow et al.  ·  Tambur, USENIX NSDI 2023](https://www.usenix.org/system/files/nsdi23-rudow.pdf) — Burst loss and recovery in videoconferencing. Research motivation for R05.

33. [IETF  ·  Media over QUIC Transport](https://datatracker.ietf.org/doc/html/draft-ietf-moq-transport) — Evolving draft for future distribution experiments. Pin the revision used.

34. [AWS  ·  Streaming Media Lens](https://docs.aws.amazon.com/pdfs/wellarchitected/latest/streaming-media-lens/wellarchitected-streaming-media-lens.pdf) — Content protection, forensic tracing and streaming operations.

35. [Galène  ·  project overview](https://galene.org/) — Lightweight conferencing designed for lectures and tutorials.

36. [Ion SFU  ·  project repository](https://github.com/ionorg/ion-sfu) — Embeddable forwarding and the division between signaling and routing.
