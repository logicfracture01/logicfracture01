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

- **Self-reliant** — Rust 2021, `std` only, 75 unit tests.
- **Non-destructive** — an edit is a JSON program; source media is never rewritten.
- **Resilient** — a job journal detects interrupted renders and resumes them.

### [logic-metals](https://github.com/logicfracture01/logic-metals) <sub>3D for machines that think</sub>

A 3D creation suite where a scene is a JSON file plus a script: quad and n-gon meshes, a modifier stack, a software rasterizer and a CPU path tracer.

- **No GUI, no binary project file** — geometry and materials are readable text.
- **Proven** — 52 tests covering primitives, modifiers and rendering, with [CI green](https://github.com/logicfracture01/logic-metals/actions).
- **No dependencies** — renders without a graphics driver.

<p align="center"><a href="https://github.com/logicfracture01/logic-metals"><img src="https://raw.githubusercontent.com/logicfracture01/logic-metals/main/examples/showcase.png" alt="A render from logic-metals" width="560"></a></p>

> **243 tests** across the three featured repositories · two green CI pipelines · MIT throughout

<details>
<summary><b>More work</b></summary>

<br>

**[logic-audio](https://github.com/logicfracture01/logic-audio)** — local-first text-to-speech for agents, with its own ONNX inference runner instead of shelling out to a TTS binary.

**[logic-router](https://github.com/logicfracture01/logic-router)** — dependency-free local router for free LLM tiers: one OpenAI-compatible endpoint, failover, bounded concurrency, circuit breakers, crash supervisor. Keys stay on the device.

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
