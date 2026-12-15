# Contributing to Gophair

Start with the [project overview](README.md) and [current question](STATE.md). A source trace, a counterexample or a reproducible test case is a useful contribution during the research phase.

## Start in Codex

Open the repository root in Codex. Keep each finished checkpoint and its evidence together in version control so a fresh session can recover the project on another machine. Never commit paid content, credentials or raw participant data.

Use the same message in a new thread or after a long break.

> Resume Gophair research from AGENTS.md and STATE.md. Tell me what we have established, what remains uncertain and which single question comes next. Teach me that step in plain English. Work through its evidence, update the checkpoint and stop after that step. Stay in research mode.

If you only want a lesson, say “Explain the current step without editing files or advancing progress.” For an independent review, say “Check the latest completed note against its primary sources. Look for evidence that could overturn it. Keep the next step unchanged unless the evidence requires reopening it.”

## One project, nine research pyramids

Each row of [the map](MAP.md) has its own research brief. Every pyramid uses the same five levels. The tip is a decision with evidence and known limits. An inconclusive result is useful.

| Level | Question | Deliverable |
| --- | --- | --- |
| 1 · Foundations | What has to be true for this feature to work? | Terms, a sequence diagram and one failure case |
| 2 · Implementations | How do two existing approaches handle it? | A source trace at named revisions and a comparison |
| 3 · Hypothesis | What could improve, and what result would prove us wrong? | A fair test plan with thresholds chosen before measuring |
| 4 · Evidence | What actually happened? | Reproducible observations or a precise blocker |
| 5 · Decision | What should we build, reuse, contribute upstream or defer? | One recommendation, assumptions and a review trigger |

## How the pieces fit

1. Read [STATE.md](STATE.md) for the current checkpoint. The first workload is drafted in [F01](notes/F01.md).
2. [QUEUE.tsv](QUEUE.tsv) is the ordered list. [MAP.md](MAP.md) explains why the tasks alternate between tracks. Each note records the outcome of one step.
3. Run `python3 tools/status.py` or `python tools/status.py` with Python 3.9 or later. It only reads files. It reports the first unfinished task and catches inconsistent checkpoints. You can also follow the queue manually.
4. Save each step under `notes/`. Keep short conclusions in [SYNTHESIS.md](SYNTHESIS.md). Record decisions that affect future work in [DECISIONS.md](DECISIONS.md).
5. The [original study](references/Gophair_Research_Plan.md) and [PDF](references/Gophair_Research_Plan.pdf) are frozen background material. Use the relevant section on demand. Assumptions in that study are open to revision.

You can split a long task across sessions. Keep the same ID, save partial findings and write one precise next action. Anyone with the latest folder can resume from that point.

## Before submitting a change

- Link the relevant step ID. State what changed and what evidence would overturn the finding.
- For source observations, include the revision, file and symbol. For measurements, include test conditions and reproducible commands.
- Run the progress checker from the project root. Keep the checkpoint unchanged for documentation-only work.
- Use [the identity guide](BRAND.md) for the name, artwork and credits.
