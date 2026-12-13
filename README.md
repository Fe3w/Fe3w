<!--
  Style: white, greys and cobalt blue; IBM Plex Sans, matching abhishek--singh.pages.dev.
  Banner: tools/banner.html rendered to assets/banner-light.png and assets/banner-dark.png (add ?theme=dark).
  Section title bars: python tools/make_titles.py
  Videos: a bare https://github.com/user-attachments/assets/<id> URL on its own
  line (blank line above and below) renders as GitHub's video player.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" width="100%" alt="Abhishek Singh. Software engineering, applied AI and system design: applied-AI systems, from system design to the GPU kernels and compilers that make them fast.">
</picture>

<h4 align="center">Open to roles in Software Development Engineer [SDE] · Applied AI · System design</h4>

<h1 align="center">
  <a href="https://abhishek--singh.pages.dev">Portfolio site ↗</a>
  &nbsp;·&nbsp;
  <a href="https://cal.com/abhishek-singh-w06otz/15-min-intro-call">Schedule a Google Meet ↗</a>
</h1>
<p align="center"><b>abhishek--singh.pages.dev</b> · projects, demos and results &nbsp;|&nbsp; Always up for a chat about software, AI and system design · <b>15 or 30 min</b></p>

## Work & Experience

### 01 · [AI Research Agent & Voice-Activated Notes, Running on Local LLMs](#voice-notes)<br><sub>Ollama · local LLMs · AI agent orchestration · human-in-the-loop · Google OAuth · cloud API integration · end-to-end encryption</sub>
### 02 · [GPU & CPU Performance Optimization for AI Workloads, Two Papers & Project](#performance)<br><sub>CUDA · Tensor Cores · NVIDIA Nsight · Intel VTune · OpenMP · AVX2</sub>
### 03 · [Systolic-Array GEMM Hardware Accelerator](#accelerator)<br><sub>SystemVerilog · simulation · FPGA · ASIC</sub>
### 04 · [LLVM 20 Loop Vectorization Analyzer](#compilers)<br><sub>C++ · LLVM 20 · compilers · GCC</sub>
### 05 · [Vision-Language-Action (VLA) Pipeline & Vision-Language Model Fine-Tuning for Robotics](#autonomy)<br><sub>vision-language models · LoRA fine-tuning · model distillation · inference optimization · NVIDIA Isaac Sim</sub>
### 06 · [Design Lead & Team Co-Head · DD Robocon 2026 National Finals](#leadership)<br><sub>national-level robotics competition · team coordination · dispute resolution · recruitment and mentoring · CAD design and integration</sub>
### 07 · [Robotics Builds: Computer Vision, ROS 2 & CAD](#builds)<br><sub>OpenCV · ROS 2 · Gazebo · CAD design (SolidWorks) · ESP32 · MQTT</sub>

### [About Me](#whoami) · [Skills](#stack) · [Contact](#contact)

**Email:** abhishekp135531@gmail.com · [Portfolio](https://abhishek--singh.pages.dev) · [Schedule a Google Meet](https://cal.com/abhishek-singh-w06otz/15-min-intro-call) · [LinkedIn](https://www.linkedin.com/in/abhishek-singh-a2003b287/) · [GitHub](https://github.com/Fe3w)

---

<a id="voice-notes"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/01-dark.svg">
  <img src="assets/titles/01-light.svg" width="100%" alt="01 · AI Research Agent & Voice-Activated Notes, Running on Local LLMs">
</picture>

<sub><code>Personal project · in daily use · code private · 2026</code> · <code>AI agents · Ollama · Whisper · local + free cloud LLMs · Python · Kotlin (Android) · Preact · SQLite · Google OAuth · Google Drive API · AES-256-GCM · SearXNG</code></sub>

A private, voice-first notebook and research assistant. I speak into the phone, in English or Hindi, and about **30 seconds later** the title is on the phone and the note is in my own laptop app: an English title, summary, decisions and next actions, with every item **backed by a quote from what I said**. All note processing runs on **local AI** (Whisper and an LLM on an 8 GB laptop GPU). **Google Cloud is the only backend**: the phone and laptop never talk directly, they swap **end-to-end encrypted** objects through Google Drive's hidden app folder, so the laptop can be off when I record. If a note asks for something, it becomes a **research plan** I approve on the phone. The **multi-agent research pipeline** then runs at the level I pick, from 3 minutes to 6 hours, and **emails a cited PDF report**. A **knowledge graph** links people, projects and ideas across notes.

- **62 of 62** AI-extracted facts **backed by a source quote**, **0 hallucinations**, after **benchmarking 3 local LLMs** on bilingual notes and adding a **quote-grounding check**.
- **119 s → 29 s** median from "stop recording" to a titled note on the phone (**−75%**), by timing every stage, switching to Drive's change feed and keeping both models loaded in VRAM.
- **0** notes lost and **0** duplicates when a proxy cut **35%** of connections, using **AES-256-GCM** objects and **UUIDv7 idempotency keys**.
- **Human-in-the-loop** agent: false automatic runs cut from **5 to 0** on 36 test phrasings, by requiring the model and a **deterministic rule check** to agree.
- **360+ automated tests** (309 laptop, 54 Android) plus headless-Chrome UI tests, and 22 written decision records.

<sub>Speed numbers were measured on the real phone with generated test notes. Accuracy numbers use generated test speech.</sub>

<p align="center"><a href="assets/media/voice-notes-app-graph.jpg"><img src="assets/media/voice-notes-app-graph.jpg" width="100%" alt="Knowledge graph with one entity selected, its links and the notes behind it" /></a><br><sub><b>Knowledge graph</b> · click an entity to see its links, a summary from my notes and the notes behind it</sub></p>

<p align="center"><a href="assets/media/voice-notes-app-home.jpg"><img src="assets/media/voice-notes-app-home.jpg" width="100%" alt="Laptop app home: system status, running research job, new results and latest notes" /></a><br><sub><b>Home</b> · live status of laptop, phone, email and sign-in, the running job, new reports and latest notes</sub></p>

<table>
  <tr>
    <td width="50%" valign="top" align="center"><a href="assets/media/voice-notes-app-note.jpg"><img src="assets/media/voice-notes-app-note.jpg" width="100%" alt="A note with AI summary, my own words and a running research job" /></a><br><sub><b>Note</b> · AI summary kept apart from my own words</sub></td>
    <td width="50%" valign="top" align="center"><a href="assets/media/voice-notes-app-jobs.jpg"><img src="assets/media/voice-notes-app-jobs.jpg" width="100%" alt="Jobs page with running and finished research jobs" /></a><br><sub><b>Jobs</b> · progress, sources found and read, and why each job finished</sub></td>
  </tr>
</table>

<p align="center"><a href="assets/media/voice-notes-architecture-dec.svg"><img src="assets/media/voice-notes-architecture-dec.svg" width="100%" alt="Architecture: capture and encrypted sync, local AI on one GPU, laptop web app with knowledge graph, human-approved research agent" /></a><br><sub><b>System architecture</b> · capture and sync, local AI on one GPU, my own workspace, and a research agent that only runs on approval</sub></p>

<p align="center"><a href="assets/media/voice-notes-research-agent.svg"><img src="assets/media/voice-notes-research-agent.svg" width="100%" alt="Research agent: five levels, a plan card, rounds of search, read, draft and gap check, and a cited report" /></a><br><sub><b>How the research agent works</b> · the plan is a research brief with a checklist; each round searches, reads, drafts and checks for gaps</sub></p>

<table>
  <tr>
<td width="62%" valign="top">

| What | Before | After | Change |
|---|---|---|---|
| Voice → title on the phone (median, 10 notes) | 119.2 s | **29.2 s** | **−75%** |
| Whisper on a 20 s clip (model kept loaded) | 3.11 s | **0.61 s** | **−80%** |
| LLM on a small request (model kept loaded) | 4.68 s | **0.20 s** | **−96%** |
| Project-name word error rate (hotwords) | 0.208 | **0.146** | **−30%** |

<sub>Both models stay loaded together (6.2 of 8.2 GB VRAM).</sub>

</td>
    <td width="38%" valign="top" align="center"><a href="assets/media/voice-notes-rounds.jpg"><img src="assets/media/voice-notes-rounds.jpg" width="100%" alt="Phone progress of one Deep research job from round 3 to round 10, report ready at 22 minutes" /></a><br><sub><b>A research run, round by round</b> · round 3 (27 sources read) to round 10 (83 read), report ready at 22 min</sub></td>
  </tr>
</table>

<p align="center"><a href="assets/media/voice-notes-app-plan.png"><img src="assets/media/voice-notes-app-plan.png" width="80%" alt="Plan waiting for approval: level, start or hold, editable search steps and the questions the report will answer" /></a><br><sub><b>Plan before it runs</b> · search steps can be unticked, reordered or re-planned; the report lists the questions it will answer</sub></p>

<p align="center"><a href="assets/media/voice-notes-rep-answer.png"><img src="assets/media/voice-notes-rep-answer.png" width="100%" alt="Report: goal, bottom line and answer with source citations" /></a><br><sub><b>Report: bottom line and answer</b> · every claim carries a source tag like [S3]</sub></p>

<p align="center"><a href="assets/media/voice-notes-rep-table.png"><img src="assets/media/voice-notes-rep-table.png" width="100%" alt="Comparison table of India, the US and China, every cell cited" /></a><br><sub><b>Comparison table</b> · every cell cited; missing facts say "not found" instead of guessing</sub></p>

<details>
<summary><b>More of the report</b> · checklist, sources (1,248 found, 81 read) and stated gaps</summary>
<br>

<p align="center"><a href="assets/media/voice-notes-rep-checklist.png"><img src="assets/media/voice-notes-rep-checklist.png" width="100%" alt="Checklist with status and sources for each item" /></a><br><sub><b>Checklist</b> · each item marked answered or partly, with the sources behind it</sub></p>

<p align="center"><a href="assets/media/voice-notes-rep-sources.png"><img src="assets/media/voice-notes-rep-sources.png" width="100%" alt="End of the sources table, reaching source S1115" /></a><br><sub><b>Sources</b> · numbers run past S1,100, each with type, site and how it was read</sub></p>

<p align="center"><a href="assets/media/voice-notes-rep-gaps.png"><img src="assets/media/voice-notes-rep-gaps.png" width="100%" alt="Gaps and low-confidence items, then the run summary" /></a><br><sub><b>Gaps, stated honestly</b> · what was not found, steps that ran out of time, and the run summary</sub></p>

</details>

<table>
  <tr>
    <td width="33%" valign="top" align="center"><img src="assets/media/voice-notes-ph-a-note.jpg" width="100%" alt="Phone: note with AI-suggested category and summary" /><br><sub><b>Note</b> · AI suggests a category</sub></td>
    <td width="33%" valign="top" align="center"><img src="assets/media/voice-notes-ph-b-plan.jpg" width="100%" alt="Phone: plan ready, waiting for approval" /><br><sub><b>Plan ready</b> · waits for approval</sub></td>
    <td width="33%" valign="top" align="center"><img src="assets/media/voice-notes-ph-c-running.jpg" width="100%" alt="Phone: research running with checklist" /><br><sub><b>Running</b> · rounds and checklist update live</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top" align="center"><img src="assets/media/voice-notes-ph-d-report.jpg" width="100%" alt="Phone: report ready with summary" /><br><sub><b>Report ready</b> · summary and checklist</sub></td>
    <td width="33%" valign="top" align="center"><img src="assets/media/voice-notes-ph-e-email.jpg" width="100%" alt="Gmail notification with the PDF report attached" /><br><sub><b>Emailed</b> · the finished report arrives as a PDF</sub></td>
    <td width="33%"></td>
  </tr>
</table>

<!-- voice-notes media -->

---

<a id="performance"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/02-dark.svg">
  <img src="assets/titles/02-light.svg" width="100%" alt="02 · GPU & CPU Performance Optimization for AI Workloads">
</picture>

<sub><code>B.Tech specialization project · two papers in preparation · 2026</code> · <code>C++17 · CUDA · Tensor Cores (WMMA) · cp.async · OpenMP · AVX2/FMA · cuBLAS · OpenBLAS · Nsight Compute · Nsight Systems · VTune</code></sub>

**[Results, Comparisons, graphs & code](https://github.com/Fe3w/GPU-CPU-Performance-Profiling_and-Optimization)** · **[Project paper (draft)](https://drive.google.com/file/d/1XhWOYI6mYyLRbKIm25UFTFQibAgZOgr0/view?usp=sharing)** · **[Review paper (draft)](https://drive.google.com/file/d/1Iqg1ht8dw_D7Ud5cnDXnYjy3pSv4l__W/view?usp=sharing)**

> **Two research papers in preparation** with my faculty guide, Dr. Vaishali Baste, at Symbiosis Institute of Technology:
> *Conditions for Profitable Kernel Fusion on Power-Constrained GPUs: An Equal-Clock Profiling Study* (this project), and
> *Architectural and Compiler Evolution of CPUs and GPUs for Deep Learning: A Review with GEMM and Fused-Attention Case Studies*.

Four AI building blocks (vector add, dot product, matrix multiply and **Transformer attention**) taken from a brute-force baseline through a **five-step optimization ladder** on an **Intel Core i7-13650HX** and an **NVIDIA RTX 4060 Laptop GPU**. Every run is timed at **locked clocks**, checked against a double-precision reference, and explained with **Nsight Compute** and **Roofline analysis**. The question at every step: **which limit was holding this kernel back, and did the change remove it?**

- **49.4× faster attention on the GPU**, step by step: tiling **4.0×** → register tiling **2.88×** → TF32 Tensor Cores **2.7×** → FP16 Tensor Cores **1.7×**, reaching 44% of measured peak.
- **Where fusion pays:** with FP16 Tensor Cores the fused kernel is **1.23–1.41× faster than an unfused cuBLAS pipeline** once the scores no longer fit in the 32 MiB L2 cache.
- **137× faster CPU matrix multiply:** blocking + threads **31.4×**, compiler **auto-vectorization 3.35×**, hand-written AVX2 only **1.07×**, then OpenBLAS a further **9.0×**.
- **Traffic is not time:** **kernel fusion** cut DRAM traffic **16.8×** on its own yet was no faster at any locked clock, because the unfused kernels were limited by shared-memory instruction throughput.
- **A laptop power cap reverses results:** under 55 W each kernel runs at its own clock (**1755–2460 MHz**), so fusion is 15% faster at equal power but not at equal clock; a simple clock model reproduces the ratio within **0.6%**.
- **700+ measured runs, 101 profiled kernels**, with measured (not datasheet) ceilings.

<p align="center"><a href="assets/media/gpu-attention-steps.png"><img src="assets/media/gpu-attention-steps.png" width="85%" alt="Attention time per optimization step: 51.9 ms naive to 1.051 ms with FP16 Tensor Cores, 49.4 times end to end" /></a><br><sub><b>Attention, step by step</b> · each arrow is the speed-up of that one step; fusion alone made it slower</sub></p>

<p align="center"><a href="assets/media/gpu-paper-rooflines.png"><img src="assets/media/gpu-paper-rooflines.png" width="100%" alt="Rooflines with measured ceilings: (a) CPU, (b) GPU vector add, dot product and GEMM, (c) GPU attention at N = 2048" /></a><br><sub><b>Rooflines with ceilings measured at locked clocks</b> · (a) CPU, (b) GPU W01–W03, (c) GPU attention with measured DRAM bytes. Filled: my stages; open: vendor libraries</sub></p>

<table>
  <tr>
    <td width="50%" valign="top" align="center"><a href="assets/media/gpu-paper-traffic-vs-time.png"><img src="assets/media/gpu-paper-traffic-vs-time.png" width="100%" alt="FP32 attention: DRAM traffic 570.4, 34.0, 22.9 MB and time 12.90, 13.80, 4.79 ms" /></a><br><sub><b>Traffic is not time</b> · fusion alone cuts traffic 16.8× and is no faster; register tiling gives 2.88×</sub></td>
    <td width="50%" valign="top" align="center"><a href="assets/media/gpu-paper-power-cap.png"><img src="assets/media/gpu-paper-power-cap.png" width="100%" alt="SM clock of each attention kernel under the 55 W cap, and fusion-only speed-up at locked clocks and under the cap" /></a><br><sub><b>The power cap reverses the result</b> · 0.92–0.95× at locked clocks, 1.151× under the 55 W cap</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center"><a href="assets/media/gpu-paper-cpu-gemm.png"><img src="assets/media/gpu-paper-cpu-gemm.png" width="100%" alt="CPU GEMM throughput per stage from 0.334 to 414 GFLOP/s against a 496 GFLOP/s peak" /></a><br><sub><b>CPU GEMM at each stage</b> · the compiler and the library did most of the work</sub></td>
    <td width="50%" valign="top" align="center"><a href="assets/media/gpu-paper-cycles-vs-clock.png"><img src="assets/media/gpu-paper-cycles-vs-clock.png" width="100%" alt="SM cycles per call against achieved SM clock for fusion only, S2a and S2b" /></a><br><sub><b>Why it flips</b> · S2a's cycles grow with clock because its DRAM-bound softmax does not speed up</sub></td>
  </tr>
</table>

<p align="center"><a href="assets/media/gpu-paper-optimization-stacks.png"><img src="assets/media/gpu-paper-optimization-stacks.png" width="100%" alt="Share of the relevant ceiling at each optimization step for the dot product, FP32 GEMM and FP16 attention" /></a><br><sub><b>Optimization stacks at equal clock</b> · steps that removed the binding limit paid off; asynchronous copies in FP16 attention made it slower</sub></p>

**CPU vs GPU race** · every version of each task races on one shared clock. The race ends when the slowest version (the simple CPU code) finishes once. Longer bars mean faster code, drawn to true scale. The race slows to ¼ speed halfway through so you can see the differences.

- **Vector add:** the GPU is about **45×** faster than the simple CPU code. Better GPU code doesn't help, because memory speed is the limit.
- **Dot product:** smarter GPU code makes it **34.5×** faster, and about **50×** faster than the simple CPU code.
- **Matrix multiply:** optimising the CPU code makes it **114×** faster. The GPU's Tensor Cores go further: about **6,200×** faster than the simple CPU code and **55×** faster than the best CPU code.
- **Attention:** fusing the steps into one kernel, then using FP16 Tensor Cores, makes the GPU **50×** faster than its own simple version, and about **1,850×** faster than the simple CPU code.

https://github.com/user-attachments/assets/d3523712-bdd1-449d-b2c5-de477e8fd905

<sub>The race is an earlier run at the laptop's default power settings, not at locked clocks, so its figures differ from the charts above.</sub>

<details>
<summary><b>Full walkthrough video (72 s)</b> · explains the comparison results: goes over each workload, each optimization step and the CPU vs GPU comparison</summary>
<br>

https://github.com/user-attachments/assets/09a2eef4-9177-4cbb-a606-08fad9ee938b

</details>

---

<a id="accelerator"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/03-dark.svg">
  <img src="assets/titles/03-light.svg" width="100%" alt="03 · Systolic-Array GEMM Hardware Accelerator">
</picture>

<sub><code>Personal project · Nov 2026</code> · complete · <code>SystemVerilog · Python · cocotb · Verilator · Yosys · nextpnr · OpenROAD (SKY130)</code></sub>

**[Results, Comparisons, graphs & code](https://github.com/Fe3w/systolic-array-gemm-accelerator)**

A matrix-multiply engine built from scratch, in the style of a **TPU matrix unit**: a **weight-stationary 8×8 array** of multiply-add units in **SystemVerilog** with **DMA**, **ping-pong buffers**, an int32 accumulator and a command controller, plus a **Python tiling compiler** that splits any **GEMM** into hardware commands and a **cycle-accurate performance model** that predicts the cycle count before the hardware runs.

<p align="center">
  <img src="assets/media/sysarray-tile.gif" width="560" alt="The systolic array computing one tile, cycle by cycle, from the RTL simulation" /><br>
  <sub><b>The array at work</b> · one frame per clock cycle (4×4 version, straight from RTL simulation): weights load from the top, inputs flow in from the left, sums flow down</sub>
</p>

| Result | Value |
|---|---|
| Random GEMMs from the tiling compiler matching NumPy | **1,000 / 1,000** (cocotb + Verilator, tests written before each block's RTL) |
| PE utilization on a 256×256×256 GEMM, with double buffering | **0.44 → 0.78** · **1.77× fewer cycles** |
| Performance model vs measured hardware cycles | **16 / 16** exact |
| FPGA flow · Lattice ECP5 (Yosys + nextpnr) | core clock **60.55 → 98.93 MHz** |
| ASIC flow · SkyWater SKY130 (OpenROAD) | **1.05 mm² core**, placed and routed, timing met at 66.7 MHz |

<p align="center"><a href="assets/media/sysarray-architecture.png"><img src="assets/media/sysarray-architecture.png" width="100%" alt="SysArray architecture: Python compiler sends commands to the controller, DMA moves data between memory, the weight buffer and the ping-pong input buffer, the 8x8 PE array feeds an int32 accumulator" /></a><br><sub><b>Architecture</b> · compiler → controller → DMA → buffers → 8×8 PE array → accumulator</sub></p>

<table>
  <tr>
    <td width="50%" valign="top"><a href="assets/media/sysarray-utilization.png"><img src="assets/media/sysarray-utilization.png" width="100%" alt="PE utilization per layer, first version vs double buffering, with the performance model's prediction" /></a><br><sub><b>Utilization</b> · first version vs double buffering, per layer, with the model's prediction</sub></td>
    <td width="50%" valign="top"><a href="assets/media/sysarray-roofline.png"><img src="assets/media/sysarray-roofline.png" width="100%" alt="Roofline of the 8x8 array: useful MACs per cycle against arithmetic intensity" /></a><br><sub><b>Roofline</b> · useful MACs per cycle against arithmetic intensity</sub></td>
  </tr>
</table>

---

<a id="compilers"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/04-dark.svg">
  <img src="assets/titles/04-light.svg" width="100%" alt="04 · LLVM 20 Loop Vectorization Analyzer">
</picture>

<sub><code>Personal project · Nov 2026</code> · complete · <code>C++ · LLVM 20 · compilers · Clang · GCC · ScalarEvolution · DependenceAnalysis · lit / FileCheck · GitHub Actions</code></sub>

**[Results, Comparisons, graphs & code](https://github.com/Fe3w/Loop-Vectorization-Analyzer)** · **[Write-up](https://github.com/Fe3w/Loop-Vectorization-Analyzer/blob/main/docs/writeup.md)** · **[Bug reproducer](https://github.com/Fe3w/Loop-Vectorization-Analyzer/blob/main/test/interchange/confused-miscompile.test)**

Why did LLVM leave this loop scalar? A **compiler plugin** that runs inside `clang -O3` just before the **loop vectorizer**, explains each rejected loop from **LLVM's own analyses** with a category, the evidence and a **source-level fix**, checks its answers against LLVM, and **repairs** one class of blocked loops. **204 lit/FileCheck tests** run in **GitHub Actions**.

- **168 of 180** mostly held-out **TSVC** loops (**93.3%**, x86-64): same reason as LLVM's own vectorizer. PolyBench 163 of 163 was the tuning set.
- **13 of 14** suggested fixes make LLVM vectorize the loop.
- **Repair pass:** up to **5.79×** on cholesky with `-ffast-math -march=native` (**1.05×** in strict FP), 60 of 60 strict-FP outputs byte-identical.
- Found and reproduced a **wrong-result bug in LLVM 20.1.2's loop-interchange pass** (checksum 1,961,666 → 171,990), fixed in LLVM 21.

<p align="center"><a href="assets/media/lva-headline.svg"><img src="assets/media/lva-headline.svg" width="100%" alt="Loop Vectorization Analyzer key results" /></a></p>

<table>
  <tr>
    <td width="50%" valign="top"><a href="assets/media/lva-pipeline.svg"><img src="assets/media/lva-pipeline.svg" width="100%" alt="How it works: the analyzer runs inside clang -O3 right before LoopVectorize, diagnoses each loop, and its diagnoses are scored against LoopVectorize's remarks" /></a><br><sub><b>How it works</b> · runs at LLVM's VectorizerStart point, scored against LLVM's remarks</sub></td>
    <td width="50%" valign="top"><a href="assets/media/lva-agreement.svg"><img src="assets/media/lva-agreement.svg" width="100%" alt="Agreement with LLVM's vectorizer per target and benchmark suite" /></a><br><sub><b>Agreement</b> · with LLVM's vectorizer, per target and suite</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><a href="assets/media/lva-speedup.svg"><img src="assets/media/lva-speedup.svg" width="100%" alt="Measured speedup of the repair pass per kernel and compiler configuration" /></a><br><sub><b>Repair speedup</b> · per kernel and flag set</sub></td>
    <td width="50%" valign="top"><a href="assets/media/lva-interchange-bug.svg"><img src="assets/media/lva-interchange-bug.svg" width="100%" alt="LLVM 20.1.2 loop-interchange wrong-result bug, fixed in LLVM 21" /></a><br><sub><b>LLVM 20.1.2 bug</b> · loop-interchange wrong result, fixed in LLVM 21</sub></td>
  </tr>
</table>

---

<a id="autonomy"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/05-dark.svg">
  <img src="assets/titles/05-light.svg" width="100%" alt="05 · Vision-Language-Action Pipeline & Vision-Language Model Fine-Tuning for Robotics">
</picture>

<sub><code>B.Tech project · 2026</code> · complete · <code>Python · NVIDIA Isaac Sim · PhysX · vision-language models (VLMs) · LoRA · OpenCV · ArUco · Dobot Magician</code></sub>

**[Results, Comparisons, graphs & code](https://github.com/Fe3w/dobot-vlm-vla-pick-place)**

- **40 s → under 8 s** decision time, with **no paid-API dependence**, by **distilling** larger models into **local vision-language models** with **LoRA fine-tuning**.
- **Consensus** across up to **4** model providers before the arm acts. **Python serial driver** for the Dobot and **ArUco-marker localization**.

<p align="center"><b>Simulation: language-conditioned pick-and-place in NVIDIA Isaac Sim</b><br><sub>Task: <i>"pick up the green cube and place it next to the cylinder"</i>. The vision-language model picks the target and reference objects, the planner routes around the other objects, and the arm places the cube and returns home.</sub></p>

<p align="center"><video src="https://github.com/user-attachments/assets/72f1b7c5-dcc6-4cdb-b394-a746c9420f2f" width="760" controls muted></video></p>

Type a task in **plain English**, such as *"pick up the green cube and place it next to the cylinder"*, and a Dobot Magician carries it out. There is **no training data** and there are **no hand-taught waypoints**. A vision-language model reads the task against an overhead camera image, but it only picks from **numbered tags** on the objects: what to pick, what to place it next to, and what to avoid. It never guesses coordinates. **Camera rays** cast into the scene turn those choices into **3D targets**. **Inverse kinematics** and an **obstacle-aware route planner** then produce a **collision-free path**, and an **automatic check** confirms the object ended up where the task asked. Every task runs in **NVIDIA Isaac Sim** first. On the real arm, an ordinary **phone camera**, calibrated with ArUco markers, **mirrors the table into the simulation**, and the Dobot only replays a path that passed in simulation.

<p align="center"><a href="assets/media/vla-architecture.svg"><img src="assets/media/vla-architecture.svg" width="100%" alt="Vision-Language-Action pipeline: a local vision-language model picks target, reference and relation from tagged objects, 4 providers must agree, camera rays give 3D targets, motion planning and an Isaac Sim check run first, then the real Dobot replays the checked path after a re-scan" /></a><br><sub><b>Vision-Language-Action (VLA) architecture</b> · decide with a vision-language model, check in simulation, then run on the real arm</sub></p>

**On the real Dobot Magician** · phone camera, ArUco markers that map pixels to the robot frame, and live object detection with pick coordinates in mm, checked against the arm's reach envelope

<table>
  <tr>
    <td width="50%" align="center"><img src="assets/media/dobot-lab-setup.jpg" width="100%" alt="Dobot Magician on the lab bench with ArUco markers and test objects" /><br><sub><b>Bench setup</b> · Dobot Magician, ArUco markers, test objects</sub></td>
    <td width="50%" align="center"><img src="assets/media/dobot-aruco-calibration.jpg" width="100%" alt="Numbered ArUco calibration markers detected in the camera image" /><br><sub><b>Calibration</b> · numbered ArUco markers link camera pixels to robot coordinates</sub></td>
  </tr>
</table>

<p align="center"><img src="assets/media/dobot-detection-1.jpg" width="100%" alt="Height map and live camera view with detected objects and their robot-frame coordinates" /><br><sub><b>Live detection</b> · height map (left) and camera view (right): each object is labelled with its x / y in mm and checked against the dashed reach rings</sub></p>

<details>
<summary><b>Second detection frame</b> · the same detection after the objects are rearranged</summary>
<br>
<img src="assets/media/dobot-detection-2.jpg" width="100%" alt="The same detection after the objects are rearranged" />
</details>

---

<a id="leadership"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/06-dark.svg">
  <img src="assets/titles/06-light.svg" width="100%" alt="06 · Design Lead & Team Co-Head · DD Robocon 2026 National Finals">
</picture>

<sub><code>Jan to Jun 2026</code> · <b>Design Lead and Team Co-Head</b> · Team Robominds, Symbiosis Institute of Technology · National Robotics Competition</sub>

Responsible for **CAD design and integration** of both robots, **oversaw and coordinated the build**, and kept the **simulation in line with the physical robots**.

- Reached the **National Finals at IIT Delhi**, one of **39 institutions** in India's qualifier for ABU Robocon, after scoring **90/100** in Stage 1.
- **Led the largest sub-team** (about 10 designers) through **9 major design iterations** of two robots under the contest's weight and size limits, **managing fabrication** and keeping simulation and **electrical work** aligned with the design.
- Designed a 25 kg **omni-wheel robot** and a 20 kg six-wheel **rocker-bogie robot**, a **scissor lift** sized with a **3,000 N** actuator against a 1,320 N worst-case load (**safety factor 2.27**), and a **5-DoF arm** sized for 113.6 kg-cm torque.
- Grew the team from **6 core members to 55** (35 active daily) through **recruitment**, an **outreach event for over 80 students** and design, computer vision and simulation **workshops**.

**[Technical Document](https://drive.google.com/file/d/1hJCpC_qRZUSHyYDyhoY7EmVvnCkF-aHr/view?usp=sharing)** · **[Stage 1 Result](https://www.linkedin.com/posts/robocon2026-robotics-innovation-ugcPost-7437088494499414016-Bv9j/)** · **[Finals Selection](https://www.linkedin.com/posts/vulavakattu-ena-vamsi_ddrobocon2026-teamrobominds-sitpune-share-7467160726441431040-KbPs/)** · **[LinkedIn Post](https://www.linkedin.com/posts/abhishek-singh-a2003b287_robocon2026-teamrobominds-automation-ugcPost-7438862846412771328-uZSR)**

https://github.com/user-attachments/assets/18fe45f4-467c-4aaa-97d2-063ad31eb409

---

<a id="builds"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/07-dark.svg">
  <img src="assets/titles/07-light.svg" width="100%" alt="07 · Robotics Builds: Computer Vision, ROS 2 & CAD">
</picture>

#### Gesture-Controlled Robotic Hand (Computer Vision)
**3D-printed** hand driven by real-time **OpenCV/MediaPipe hand tracking**. Commands stream over **MQTT** to an **ESP32** in **under 100 ms**. I wrote the **ESP32 subscriber firmware** and made **CAD** changes for mechanical alignment.

https://github.com/user-attachments/assets/1f63cb8e-624d-42df-a676-d73537d68324

#### ROS 2 TurtleBot3 Target Tracking with LiDAR Collision Avoidance
<sub><code>Python · ROS 2 Humble · Gazebo · TurtleBot3 · OpenCV</code> · **[Results, Comparisons, graphs & code](https://github.com/Fe3w/Pepermint_task1_abhishek)**</sub>

A two-node **ROS 2** package: **OpenCV visual servoing** chases a target, and a **LiDAR** check stops the robot at 0.5 m, in **Gazebo**.

<details>
<summary><b>TurtleBot3 videos</b> · target pursuit and LiDAR stop</summary>
<br>

**Target search, acquisition and pursuit** · the TurtleBot3 rotates in place to locate the target, then follows it using proportional visual servoing on the image-centre error.

https://github.com/user-attachments/assets/8b71ba75-8a89-4cfd-ae5a-b8ca14dbee04

**LiDAR-based collision avoidance** · as the robot closes in, the frontal-cone range check commands zero velocity before contact.

https://github.com/user-attachments/assets/fcea9351-c6b0-4003-a7d3-23be096ce114

</details>

<details>
<summary><b>Python tooling</b></summary>
<br>

- OCR-based PDF retrieval (PyMuPDF, pytesseract): scans nested folders, falls back to OCR on scanned pages, finds PDFs by keyword
- Face-similarity search integrated with the Google Drive API (OAuth)
- Automated image-dataset preprocessing and splitting for CNN training
- Scripted Gazebo simulation runs; used the data to fine-tune bipedal robot control models

</details>

---

<a id="whoami"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/08-dark.svg">
  <img src="assets/titles/08-light.svg" width="100%" alt="08 · About Me">
</picture>

**Software engineer** building **applied-AI systems**, from **system design** to the **GPU kernels and compilers** that make them fast. B.Tech in Robotics & Automation (Honors in **Embedded Systems**, class of 2027) from Symbiosis Institute of Technology, Pune.

| **Software engineering** | **Applied AI** |
|---|---|
| System design & integration | Multi-agent system design & AI architecture |
| Automated testing & reliability | Model optimization & distillation |
| Performance profiling & custom CUDA kernels | Model evaluation & grounding |

### Open to roles in

**Software Development Engineer [SDE]** · **Applied AI** · **System design**

### Education

**Symbiosis Institute of Technology, Pune** · Jun 2027<br>
B.Tech, Robotics & Automation Engineering (Honors: **Embedded Systems**) · CGPA 7.65/10

- **Core coursework:** Data Structures and Algorithms, Operating Systems, Machine Learning, Deep Learning, Reinforcement Learning, Computer Vision, Probabilistic Robotics, Control Systems, Robotics Operating System, Microcontrollers and Embedded C, Database Management, Data Visualization and Reporting
- **Embedded Systems specialization:** ARM Cortex-M4/M7 architecture (NVIC, MPU, AHB/APB buses), STM32 with an RTOS, CAN
- **Specialization project and papers:** CPU and GPU kernel optimization and Roofline profiling, presented and defended before a review panel; two papers in preparation with my faculty guide ([Project paper draft](https://drive.google.com/file/d/1XhWOYI6mYyLRbKIm25UFTFQibAgZOgr0/view?usp=sharing) · [Review paper draft](https://drive.google.com/file/d/1Iqg1ht8dw_D7Ud5cnDXnYjy3pSv4l__W/view?usp=sharing))
- **B.Tech project:** Vision-Language-Action (VLA) pipeline for robotic pick-and-place on a Dobot Magician ([GitHub & Video](https://github.com/Fe3w/dobot-vlm-vla-pick-place))
- **Areas of focus:** software engineering, system design, applied AI, GPU and CPU performance, compilers, hardware accelerators

### Self-paced courses, certifications and competitions

- [**Compilers (CS143)**](https://www.edx.org/learn/computer-science/stanford-university-compilers), Stanford: lexing and parsing · semantic analysis · code generation · optimization
- [**Advanced Compilers (CS 6120)**](https://www.cs.cornell.edu/courses/cs6120/2025fa/syllabus/), Cornell: LLVM IR · SSA · dataflow analysis · loop optimization
- [**Accelerated Computing (6.S894)**](https://accelerated-computing.academy/fall25/syllabus/), MIT: GPU architecture · memory hierarchy · CUDA · Tensor Cores
- [**Advanced VLSI Design: Digital, Analog, Timing & Testability**](https://drive.google.com/file/d/14xbcO5Z9RVbw99O9yGVb4T5x_nLSX05l/view?usp=sharing), Compcarta: digital and analog design · timing analysis · design for testability
- **NPTEL:**
  - [Deep Learning for Computer Vision](https://nptel.ac.in/courses/106106224) (IIT Hyderabad): CNNs · vision transformers · generative models
  - [Advanced Robotics](https://nptel.ac.in/courses/112104316) (IIT Kanpur): kinematics · dynamics · trajectory planning
  - [Linear Systems Theory](https://nptel.ac.in/courses/108106150) (IIT Madras): state-space models · controllability · observability
  - [Nonlinear Dynamical Systems and Control](https://nptel.ac.in/courses/117106483) (IIT Madras): Lyapunov stability · nonlinear control
- **Anthropic Claude Academy:** [Claude Code 101](https://academy.claude.com/verify/18dee0f0a88d123aab179f09a9f28a62) · [Building Effective Human-Agent Teams](https://academy.claude.com/verify/5392f952781c03e24ed978f5051ba2d4) · [AI Fluency: Framework & Foundations](https://academy.claude.com/verify/c59696dd82b0b5935b39ae5b0767d094) · [Claude 101](https://academy.claude.com/verify/8a6a51e1f9494067b299650ba9b5cb2f) · [Introduction to Claude Cowork](https://academy.claude.com/verify/8a79c39b323411a5cf30831e3befc02e)
- **MathWorks Onramps:** [MATLAB](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=089e1020-fc5a-440d-ab63-7546c4606c4c&) · [Simulink](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=297b731c-fbac-485c-9db2-23cec1a4b637&) · [Stateflow](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=6c42719f-1760-40e9-81f2-1c84f375d3e6&) · [Signal Processing](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=c0060d94-bd6f-455c-9f9b-27faee2f59d0&) · [Circuit Simulation](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=e8de2635-0b29-4ba6-850b-248a567c2189&) · [System Composer](https://matlabacademy.mathworks.com/progress/share/certificate.html?id=0b91ad1e-85f7-443f-9585-c632a5bc386d&)
- **Competition:** e-Yantra (IIT Bombay), FPGA track, **Team Lead**: SystemVerilog traffic-light controller on a Cyclone IV FPGA, reached round 3

---

<a id="stack"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/09-dark.svg">
  <img src="assets/titles/09-light.svg" width="100%" alt="09 · Skills">
</picture>

| Area | Skills |
|---|---|
| **Languages** | C++ · C · Python · CUDA · SystemVerilog |
| **GPU & CPU performance** | GPU architecture · memory hierarchy · Tensor Cores · OpenMP · AVX2 · NVIDIA Nsight · Intel VTune · Roofline analysis |
| **Compilers** | LLVM · Clang · GCC |
| **Software engineering** | System design & integration · automated testing & reliability · performance profiling · SQLite |
| **Applied AI** | Multi-agent system design · AI architecture · model evaluation & grounding · retrieval with citations · local LLMs (Ollama) · Google Cloud integration · Claude Code |
| **Model optimization** | LoRA fine-tuning · knowledge distillation · quantized inference · vision-language model latency **40 s → under 8 s** |
| **Robotics & simulation** | ROS 2 · Gazebo · NVIDIA Isaac Sim · NVIDIA Isaac Lab · OpenCV |
| **Embedded** | STM32 (ARM Cortex-M) · ESP32 · RTOS · CAN |
| **Tools** | Linux · Git · GitHub Actions · MATLAB/Simulink · SolidWorks · Fusion 360 |

---

<a id="contact"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/10-dark.svg">
  <img src="assets/titles/10-light.svg" width="100%" alt="10 · Contact">
</picture>

<div align="center">

**Always up for a chat about software, AI and system design. Send an email or schedule a Google Meet.**

**Email:** abhishekp135531@gmail.com

<h1 align="center"><a href="https://abhishek--singh.pages.dev">Portfolio site ↗</a> &nbsp;·&nbsp; <a href="https://cal.com/abhishek-singh-w06otz/15-min-intro-call">Schedule a Google Meet ↗</a></h1>

[Email](mailto:abhishekp135531@gmail.com) · [LinkedIn](https://www.linkedin.com/in/abhishek-singh-a2003b287/) · [GitHub](https://github.com/Fe3w) · [LeetCode](https://leetcode.com/u/Abhishek_P_S_/) · [X](https://x.com/Fe3ws_)

`SOFTWARE ENGINEERING · APPLIED AI · SYSTEM DESIGN · GPU & COMPILER PERFORMANCE` · Pune, Maharashtra, IN

<br>

<img src="assets/media/art-umbrella.gif" width="260" alt="Animated glitch-art figure under an umbrella" />

</div>
