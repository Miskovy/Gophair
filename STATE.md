# Gophair · Research checkpoint

Current = F04

## Last completed

[F03](notes/F03.md) traces Noor’s reconnect during a speaker invitation and device removal. The proposed rule in [D005](DECISIONS.md) separates the room permission decision, actual router enforcement and protection of future frames. A stale publisher might still encrypt for the old group. Discord’s DAVE describes such a transition. RFC 9420 §14 covers competing Commits. Pinned LiveKit and OpenMLS code illustrates separate session and group state changes.

This is a research trace. No experiment ran. The device binding, proof of sender switching, assumptions about lease expiry, exposure during a partition and cost of a pause remain open. See [X01 and X02](SYNTHESIS.md). No production stack selected.

## One question for the next session

What comparison rules would let us tell whether a cheaper private class still gives students the same usable lesson?

Read [the assigned study](references/Gophair_Research_Plan.md) §§12–14, [F01](notes/F01.md), [F02](notes/F02.md) and [F03](notes/F03.md). Write the F04 comparison manifest in notes/F04.md using the [note template](templates/NOTE.md).

## Exit condition

Specify target builds, synthetic clips, workload, network, client and server budgets, privacy parity, cost accounting, pass criteria and uncertainty rules. Distinguish eligible reconnect failures from intentional denials. Mark unknowns and spending limits explicitly. No paid testing is authorized. Stop after the manifest.
