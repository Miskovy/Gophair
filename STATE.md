# Gophair · Research checkpoint

Current = F03

## Last completed

[F02](notes/F02.md) traces a private listener from sign-in to first speech. Room admission, a secure connection to the SFU, group keys, authenticated frames and audio output can occur at different times. A hop can deliver a protected frame before the listener has its key. RFC 9605 §4.4.4 explains this case. The pinned LiveKit JS source shows separate support checks and receiver setup. See [D004](DECISIONS.md) and [X01](SYNTHESIS.md).

The join order and failures are proposals. Independent instructor verification, binding the admitted device to its group credential, browser behavior and timing remain open. No experiment ran. No engine or protocol stack was selected.

## One question for the next session

What should happen if a listener loses Wi-Fi during a role change and tries to resume as a moderator removes that device?

Read the assigned [F01 workload](notes/F01.md), [F02 join](notes/F02.md) and [study §§6–7](references/Gophair_Research_Plan.md). Verify the relevant standards. Trace one reconnect with a pending speaker invitation and removal in notes/F03.md using the [template](templates/NOTE.md).

## Exit condition

Show which connection and role are authoritative. Distinguish when permission and delivery stop from when the removed device loses access to future media keys. Explain what to do if either cannot be confirmed, including what a moderator can safely report. Keep this a research trace.
