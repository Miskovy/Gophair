<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-panel.svg">
    <img src="assets/gophair-logo.png" width="410" alt="Gophair">
  </picture>
</p>

<p align="center"><strong>Put your Go app on air.</strong></p>

<p align="center">
  <a href="references/Gophair_Research_Plan.pdf">Research plan</a> ·
  <a href="MAP.md">Research map</a> ·
  <a href="STATE.md">Current question</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

## What is Gophair?

Gophair is a research project exploring how Go applications could host WebRTC meetings, screen sharing and live broadcasts. The goal is an open-source engine developers can embed in an application or run as a separate service.

Gophair is intended as a general-purpose, Go-native communications and broadcasting engine. Softiq is the primary reference application. Its classroom rules illustrate how an application could use [configurable mechanisms](POLICY.md).

**Status · Research phase.** This repository contains the architecture study, research notes and a progress checker. There is no installable media engine yet.

## The first test

Imagine an instructor changes a single character in a line of code. A student on a weak connection hears the explanation, but their screen still shows the old line. The call stayed connected. The student missed the lesson.

Our [first proposed comparison](notes/F01.md) puts one instructor and 50 students in a private classroom. We want to know how quickly students see the correct line, how much speech they miss and what each usable student-hour costs. We will compare systems under the same privacy and quality requirements.

## What we’re investigating

| Question | Research tracks |
| --- | --- |
| Who can join a private call, and who can decrypt it? | [Browser and transport](tracks/R01.md) · [Encryption](tracks/R02.md) · [Access and protection](tracks/R09.md) |
| Can a slow connection affect everyone else in the room? | [Go media router](tracks/R03.md) · [Classroom quality](tracks/R04.md) · [Recovery](tracks/R05.md) |
| When does a larger audience justify more infrastructure? | [Regional scaling](tracks/R06.md) · [Broadcast and recording](tracks/R07.md) · [Room operations](tracks/R08.md) |

A private classroom should keep media keys on verified participant devices. A produced broadcast may need an authorized worker to mix or record media. These are separate design proposals. Moving between them must be an explicit choice.

## Follow the research

Start with the [architecture study](references/Gophair_Research_Plan.md) or its [20-page PDF](references/Gophair_Research_Plan.pdf). The [54-step queue](QUEUE.tsv) connects each question to a research note. We record [decisions](DECISIONS.md) and [findings across tracks](SYNTHESIS.md) separately so you can trace a recommendation back to its evidence.

To see the next open question, run the read-only checker from the repository root with Python 3.9 or later.

```sh
python3 tools/status.py
```

The [contributor guide](CONTRIBUTING.md) explains how to review a finding, resume a Codex session and save the next checkpoint.

## Meet Pip

<img align="right" src="assets/pip.png" width="104" alt="Pip the cyan gopher waving with one paw on his broadcast headset">

Pip is Gophair’s on-air gopher. His red microphone matches the live indicator above the **i** in the wordmark.

The mascot adapts the [Go Gopher](https://go.dev/blog/gopher) by Renee French, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [identity guide](BRAND.md) for the artwork, changes and credit. Gophair is independent of Google and the Go project.
