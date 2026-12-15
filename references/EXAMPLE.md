# How to separate a fact from a research idea

Source checked 15 December 2026. [RFC 9605, section 6.2](https://www.rfc-editor.org/rfc/rfc9605.html#section-6.2) explains a race between a membership key update and delivery of a video keyframe. A keyframe is a picture a decoder can use without earlier pictures.

**Documented mechanism.** A new viewer can receive a keyframe encrypted under an older key. Later frames may decrypt correctly yet depend on an earlier picture that the viewer missed. The RFC describes sending a fresh keyframe after the sender switches keys.

**Open hypothesis.** During a class join burst, consolidating duplicate requests for the same screen layer and key epoch might save upstream bytes. An epoch is a period during which the group uses a particular key state. This optimization could also increase time to readable text.

**Test proposal.** Use section 18 of the study. Compare the ordinary request policy, key-aware refresh, and key-aware refresh with duplicate suppression. Measure burst bytes, first readable line, speech gaps and verified removal completion. Never delay key revocation to save bandwidth.

**Unknown.** The magnitude of the effect, browser constraints, and whether any particular implementation already handles the case. This example establishes no bug and no performance advantage.

See also [section 7.2](https://www.rfc-editor.org/rfc/rfc9605.html#section-7.2) on why shared symmetric media protection alone cannot prove instructor identity against a malicious insider.
