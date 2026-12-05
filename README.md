<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/header-light.svg?v=7">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/header-dark.svg?v=7" alt="Raghav Singh — Logic Fracture" width="100%">
</picture>

**Media tools that agents can operate.** A project is a JSON document a model can read and rewrite; the render is deterministic, so it can be diffed, versioned and re-run. Video, motion graphics, 3D and voice — plus the router that keeps them running offline.

Local-first · MIT · no binary project files · Rust, TypeScript, Python · [live page ↗](https://logicfracture01.github.io/logicfracture01/)

**[Open the live profile page ↘](https://logicfracture01.github.io/logicfracture01/)**

<sub>[00 Now](#user-content-00--now) · [01 Selected work](#user-content-01--selected-work) · [02 How they are built](#user-content-02--how-they-are-built) · [03 Logic Fracture](#user-content-03--logic-fracture) · [↑ top](#)</sub>

<p>
  <a href="https://github.com/logicfracture01/logic-motion/actions"><img src="https://img.shields.io/github/actions/workflow/status/logicfracture01/logic-motion/ci.yml?branch=main&style=flat-square&label=motion%20ci&labelColor=0b0b10" alt="logic-motion CI"></a>
  <a href="https://github.com/logicfracture01/logic-metals/actions"><img src="https://img.shields.io/github/actions/workflow/status/logicfracture01/logic-metals/ci.yml?branch=main&style=flat-square&label=metals%20ci&labelColor=0b0b10" alt="logic-metals CI"></a>
  <a href="https://github.com/logicfracture01/logic-motion/commits/main"><img src="https://img.shields.io/github/last-commit/logicfracture01/logic-motion?style=flat-square&label=last%20commit&labelColor=0b0b10" alt="last commit"></a>
</p>

### Start here

| If you want to… | Start with |
| --- | --- |
| Cut and render video from a JSON program | [**logic-edit**](https://github.com/logicfracture01/logic-edit) |
| Animate keyframes, masks and cameras | [**logic-motion**](https://github.com/logicfracture01/logic-motion) |
| Model, subdivide and path-trace in 3D | [**logic-metals**](https://github.com/logicfracture01/logic-metals) |
| Turn text into mastered speech, with timings | [**logic-audio**](https://github.com/logicfracture01/logic-audio) |
| Keep a pool of free LLM keys alive | [**logic-router**](https://github.com/logicfracture01/logic-router) |

<!-- NOW:START -->
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-dark.svg?v=2" alt="" width="100%">
</picture>

00 — Now

<sub>Auto-refreshed · 2026-12-05 07:26 UTC · [workflow](https://github.com/logicfracture01/logicfracture01/actions/workflows/now.yml)</sub>

- **Latest push** — `logic-edit`, 2026-12-05 · 22 commits in the last 7 days
- **Latest release** — `logic-motion v0.3.0` · `logic-edit v0.0.2`
- **CI green** — `logic-motion`, `logic-metals`
- **Suite** — 5 public repositories · 262 tests · MIT
<!-- NOW:END -->

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-dark.svg?v=2" alt="" width="100%">
</picture>

01 — Selected work

### [logic-motion](https://github.com/logicfracture01/logic-motion) <sub>motion graphics for LLMs · v0.3.0</sub>

A CLI-first compositor. Compositions, layers, keyframes, expressions, masks, track mattes, 2.5D cameras, particles and text animators are plain JSON — a model can author the whole project.

- **Deterministic** — the same project renders the same frames, so output can be diffed and reviewed.
- **Proven** — 116 tests across the model, animation and SVG output, with [CI green](https://github.com/logicfracture01/logic-motion/actions).
- **Bounded** — dependency-free Rust core; `rsvg-convert` and `ffmpeg` sit only at the edges.

<details>
<summary><b>Run it</b></summary>

<br>

```sh
cargo install --path .        # installs the `lm` command
lm init --name "First Film" --size 1920x1080 --fps 30 --duration 6
lm layer add text Title --text "HELLO, AGENT" --font Arvo --size 180
lm key set Title transform.scale 0 0.6,0.6 --ease backOut
lm render -o film.mp4
```

</details>

<a href="https://github.com/logicfracture01/logic-motion/blob/main/examples/demo/demo.mp4"><img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/demo.gif" alt="logic-motion demo, 8 seconds, animated" width="100%"></a>

### [logic-edit](https://github.com/logicfracture01/logic-edit) <sub>a video editor for the terminal</sub>

No ffmpeg, no ffprobe, no external media binaries. The entire media path — JSON, PNG, BMP, PNM, WAV, APNG, AVI, GIF, JPEG — is implemented in the repository.

- **Self-reliant** — Rust 2021, `std` only, 94 unit tests.
- **Non-destructive** — an edit is a JSON program; source media is never rewritten.
- **Resilient** — a job journal detects interrupted renders and resumes them.

<details>
<summary><b>Run it</b></summary>

<br>

```sh
cargo build --release          # no network, no crates
logic-edit init . --name demo --width 1280 --height 720 --fps 30
logic-edit add --type color --color '#cc2222' --duration 3
logic-edit render --out out.apng
```

</details>

### [logic-metals](https://github.com/logicfracture01/logic-metals) <sub>3D for machines that think</sub>

A 3D creation suite where a scene is a JSON file plus a script: quad and n-gon meshes, a modifier stack, a software rasterizer and a CPU path tracer.

- **No GUI, no binary project file** — geometry and materials are readable text.
- **Proven** — 52 tests covering primitives, modifiers and rendering, with [CI green](https://github.com/logicfracture01/logic-metals/actions).
- **No dependencies** — renders without a graphics driver.

<details>
<summary><b>Run it</b></summary>

<br>

```sh
npm link                       # puts `lm` on your PATH
lm new bracket                 # scene.json + assets/
lm build bracket/scene.json    # evaluate, validate, report volumes
lm render bracket/scene.json   # -> bracket/scene.png
```

</details>

<p align="center"><a href="https://github.com/logicfracture01/logic-metals"><img src="https://raw.githubusercontent.com/logicfracture01/logic-metals/main/examples/showcase.png" alt="A render from logic-metals" width="560"></a></p>

### [logic-audio](https://github.com/logicfracture01/logic-audio) <sub>studio-grade speech for agents · local</sub>

Local-first text-to-speech with its own neural inference runner: a small C harness talks to ONNX Runtime directly instead of shelling out to Piper. Kokoro-82M is the default voice; Piper, eSpeak and cloud engines sit behind one contract.

- **Performed** — performance markup, an SSML subset, multi-speaker scripts, and per-line mastering: trim, de-ess, EQ, compression, EBU R128 loudness.
- **Machine-readable** — JSON segment and word timings, SRT/VTT subtitles, deterministic caching; one line of text or stdin.
- **Audible** — [8.4 s demo](https://github.com/logicfracture01/logic-audio/blob/master/demo/logic-audio-demo.mp3): Kokoro `am_michael`, mastered to −18.4 LUFS.

<details>
<summary><b>Run it</b></summary>

<br>

```sh
logic-audio say "Every line is performed, mastered, and measured. [pause 300] Locally." \
  --engine kokoro --voice am_michael --preset narration \
  --format mp3 -o voice.mp3
```

</details>

### [logic-router](https://github.com/logicfracture01/logic-router) <sub>one endpoint for free LLM tiers</sub>

A dependency-free local router: one OpenAI-compatible endpoint in front of free provider keys, a small dashboard, automatic failover. Node reference implementation, with a Rust port in the same repository.

- **Bounded** — at most 64 upstream calls in flight and 4 per key, with a FIFO queue that answers `503` + `Retry-After` instead of exhausting memory.
- **Self-healing** — circuit breakers with jittered backoff and a half-open probe, a supervisor that restarts crashes and hangs, atomic state writes.
- **On-device** — binds to `127.0.0.1` only; keys never leave the machine.

<details>
<summary><b>Run it</b></summary>

<br>

```sh
git clone https://github.com/logicfracture01/logic-router.git
cd logic-router
npm start                      # supervisor + dashboard on 127.0.0.1:20129
```

</details>

> **262 tests** across logic-motion, logic-edit and logic-metals · two green CI pipelines · MIT throughout

<details>
<summary><b>More work</b></summary>

<br>

**VRENLY** — tooling, asset storage and analytics for a video channel.

</details>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-dark.svg?v=2" alt="" width="100%">
</picture>

02 — How they are built

- **JSON is the project file.** Anything a model writes, a person can audit.
- **Deterministic output.** Same input, same bytes — artifacts can be diffed, versioned and re-rendered.
- **Zero dependencies where avoidable.** `std`-only Rust, no npm, no external binaries.
- **Local-first.** Keys, media and models stay on the machine.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-dark.svg?v=2" alt="" width="100%">
</picture>

03 — Logic Fracture

**Logic Fracture** is the other half of the work: consent-gated security assessment. No mission runs until the target owner has cryptographically authorised that exact scope. Every action is recorded in a hash-chained ledger, secrets are scrubbed before a model sees tool output, and the result ships as a signed, offline-verifiable `.lfd` evidence container.

> The platform that cannot prove consent is not a security tool.

<sub>© 2026 Raghav Singh · Logic Fracture · Every claim above is MIT-licensed and checkable in the repositories. · [↑ top](#)</sub>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/logicfracture01/logicfracture01/master/assets/wall-dark.svg?v=2" alt="" width="100%">
</picture>
