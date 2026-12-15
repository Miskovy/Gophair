# Working agreement for Gophair research

Use **Gophair** in prose and `gophair` in repository and package names. The [identity guide](BRAND.md) documents the original wordmark and Pip. Maintain the distinction between research goals and demonstrated results. Keep the project independent of Softiq.

## Start every session

Read STATE.md and the relevant row in QUEUE.tsv. Run `python3 tools/status.py` when available. Read the current note if it exists, the latest handoff and the assigned brief. Read only relevant earlier notes, decisions and referenced sections. Do not assume a prior chat or memory is available. If a handoff conflicts with a note, reconcile the evidence and repair the handoff before advancing. Preserve the user's work.

## Teaching and research

- Default to one queue item per request to continue, with one question at a time. Honor an explicit change of scope. Start with a short explanation of why this matters for a real instructor or student. Define new terms, work through one example and diagram the path when helpful. Explain the tradeoff and how a conclusion could be wrong.
- Research is the current scope. Keep production engine code, Softiq changes, cloud spending and publication outside this assignment. A test plan is allowed. Running a new experiment requires a suitable authorized environment and scope. Use synthetic inputs on systems the researcher controls. Do not handle real class media.
- Prioritize standards, published research, official documentation and pinned source code. Record URLs and section names or commit, path and symbols. Distinguish documented behavior, code observations, measurements, proposals and open questions. Never infer a defect from an old issue or claim a result from a design.
- Compare candidates under the same workload, quality and privacy rules. Disclose mismatches. Look for disconfirming evidence and simpler alternatives. Include client cost. Keep strict private and authorized production modes distinct. Never promise copy prevention.
- If evidence is inaccessible, preserve useful findings and exactly what remains. Do not mark an unrun experiment complete. An explicit evidence-backed deferral can close a research question if it states the missing capability, resulting scope restriction and trigger to revisit. Do not count it as a pass.

## Finish or pause

1. Create or update notes/<ID>.md using templates/NOTE.md. First line must be exactly `# <ID> | ACTIVE`, `# <ID> | BLOCKED`, `# <ID> | DEFERRED` or `# <ID> | DONE`, substituting the actual ID. Use DONE only when the queue deliverable is present. For a pause, include the exact missing input or next action.
2. Record durable changes in DECISIONS.md and affected cross-track results in SYNTHESIS.md. Retain superseded decisions with reasons. When evidence changes, identify affected downstream conclusions and reopen the earliest invalid note as ACTIVE. Review dependent notes before restoring them.
3. Replace STATE.md with a concise handoff under 350 words. Keep one line `Current = <ID>` for the first missing, ACTIVE or BLOCKED note. Use END only after all items close. State the last evidence, uncertainties, where to read, one next action and its exit condition.
4. Run the checker again or cross-check the queue manually. Report what was established, what is uncertain, the files touched and the next question. Stop at that boundary. An explanation-only or review-only request does not advance the queue.
