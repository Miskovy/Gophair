# Gophair · Research checkpoint

Current = R02.L1

## Last completed

The maintainer accepted F01–F05 after independent review. Keep [F05’s open questions and reopening criteria](notes/F05.md), [F04’s comparison rules](notes/F04.md) and [D007–D009](DECISIONS.md). Numerical limits, calibration, equivalent enforcement, costs and X02’s quality margin remain open. D010 registers go2rtc as supplementary for R01, R03, R05 and R07. Primary comparisons stand.

[R01.L1](notes/R01.L1.md) is complete and awaits independent review. Stop here until reviewed. The trace follows keyframe E41 and dependent edit E42. RFC 9605 §6.2 explains how a newcomer can decrypt E42 yet lack E41. The pinned go2rtc source illustrates playback selection. D011 proposes checking the visible synthetic revision and critical text under F04’s accepted clocks, with clock and sampling uncertainty. Verify protection from the first frame separately. See [X01 and X02](SYNTHESIS.md).

Exact browser support, protected packet formats, first-frame protection, credential binding and reliable display observation remain unverified. No experiments, spending, performance claims, implementation or architecture selection.

## Next action after review

Trace how an admitted device gains access to private media and how a removed device can lose access to future frames. Read [R02.L1](tracks/R02.md#r02l1), [F02](notes/F02.md), [F03](notes/F03.md), [R01.L1](notes/R01.L1.md) and [study](references/Gophair_Research_Plan.md) sections 4–6 and 18.

## Exit condition

Explain DTLS-SRTP, SFrame, MLS, device identity, epoch transitions and visible metadata through one success and one failure. Separate standard guarantees from proposed trust assumptions. Stop after R02.L1. No Level 2 work.
