<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/header-light.svg?v=6">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/header-dark.svg?v=6" alt="Raghav Singh — Logic Fracture" width="100%">
</picture>

**Media tools that agents can operate.** A project is a JSON document a model can read and rewrite; the render is deterministic, so it can be diffed, versioned and re-run. Video, motion graphics, 3D and voice — plus the router that keeps them running offline.

Local-first · MIT · no binary project files · Rust, TypeScript, Python

## 01 — Selected work

### [logic-motion](https://github.com/logicfracture01/logic-motion) <sub>motion graphics for LLMs · v0.3.0</sub>

A CLI-first compositor. Compositions, layers, keyframes, expressions, masks, track mattes, 2.5D cameras, particles and text animators are plain JSON — a model can author the whole project.

- **Deterministic** — the same project renders the same frames, so output can be diffed and reviewed.
- **Proven** — 116 tests across the model, animation and SVG output, with [CI green](https://github.com/logicfracture01/logic-motion/actions).
- **Bounded** — dependency-free Rust core; `rsvg-convert` and `ffmpeg` sit only at the edges.

<a href="https://github.com/logicfracture01/logic-motion"><img src="https://raw.githubusercontent.com/logicfracture01/logic-motion/main/docs/omnibus/frame-structure.png" alt="A frame from logic-motion's omnibus render" width="100%"></a>

### [logic-edit](https://github.com/logicfracture01/logic-edit) <sub>a video editor for the terminal</sub>

No ffmpeg, no ffprobe, no external media binaries. The entire media path — JSON, PNG, BMP, PNM, WAV, APNG, AVI, GIF, JPEG — is implemented in the repository.

- **Self-reliant** — Rust 2021, `std` only, 94 unit tests.
- **Non-destructive** — an edit is a JSON program; source media is never rewritten.
- **Resilient** — a job journal detects interrupted renders and resumes them.

### [logic-metals](https://github.com/logicfracture01/logic-metals) <sub>3D for machines that think</sub>

A 3D creation suite where a scene is a JSON file plus a script: quad and n-gon meshes, a modifier stack, a software rasterizer and a CPU path tracer.

- **No GUI, no binary project file** — geometry and materials are readable text.
- **Proven** — 52 tests covering primitives, modifiers and rendering, with [CI green](https://github.com/logicfracture01/logic-metals/actions).
- **No dependencies** — renders without a graphics driver.

<p align="center"><a href="https://github.com/logicfracture01/logic-metals"><img src="https://raw.githubusercontent.com/logicfracture01/logic-metals/main/examples/showcase.png" alt="A render from logic-metals" width="560"></a></p>

### [logic-audio](https://github.com/logicfracture01/logic-audio) <sub>studio-grade speech for agents · local</sub>

Local-first text-to-speech with its own neural inference runner: a small C harness talks to ONNX Runtime directly instead of shelling out to Piper. Kokoro-82M is the default voice; Piper, eSpeak and cloud engines sit behind one contract.

- **Performed** — performance markup, an SSML subset, multi-speaker scripts, and per-line mastering: trim, de-ess, EQ, compression, EBU R128 loudness.
- **Machine-readable** — JSON segment and word timings, SRT/VTT subtitles, deterministic caching; one line of text or stdin.
- **Audible** — [8.4 s demo](https://github.com/logicfracture01/logic-audio/blob/master/demo/logic-audio-demo.mp3): Kokoro `am_michael`, mastered to −18.4 LUFS.

### [logic-router](https://github.com/logicfracture01/logic-router) <sub>one endpoint for free LLM tiers</sub>

A dependency-free local router: one OpenAI-compatible endpoint in front of free provider keys, a small dashboard, automatic failover. Node reference implementation, with a Rust port in the same repository.

- **Bounded** — at most 64 upstream calls in flight and 4 per key, with a FIFO queue that answers `503` + `Retry-After` instead of exhausting memory.
- **Self-healing** — circuit breakers with jittered backoff and a half-open probe, a supervisor that restarts crashes and hangs, atomic state writes.
- **On-device** — binds to `127.0.0.1` only; keys never leave the machine.

> **262 tests** across logic-motion, logic-edit and logic-metals · two green CI pipelines · MIT throughout

<details>
<summary><b>More work</b></summary>

<br>

**VRENLY** — tooling, asset storage and analytics for a video channel.

</details>

## 02 — How they are built

- **JSON is the project file.** Anything a model writes, a person can audit.
- **Deterministic output.** Same input, same bytes — artifacts can be diffed, versioned and re-rendered.
- **Zero dependencies where avoidable.** `std`-only Rust, no npm, no external binaries.
- **Local-first.** Keys, media and models stay on the machine.

## 03 — Logic Fracture

**Logic Fracture** is the other half of the work: consent-gated security assessment. No mission runs until the target owner has cryptographically authorised that exact scope. Every action is recorded in a hash-chained ledger, secrets are scrubbed before a model sees tool output, and the result ships as a signed, offline-verifiable `.lfd` evidence container.

> The platform that cannot prove consent is not a security tool.

<sub>© 2026 Raghav Singh · Logic Fracture · Every claim above is MIT-licensed and checkable in the repositories.</sub>
