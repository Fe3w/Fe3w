<!--
  Style: white, greys and cobalt blue; IBM Plex Sans, matching abhishek--singh.pages.dev.
  Banner: tools/banner.html rendered to assets/banner-v3-light.png and assets/banner-v3-dark.png (add ?theme=dark).
  Section title bars: python tools/make_titles.py
  Videos: a bare https://github.com/user-attachments/assets/<id> URL on its own
  line (blank line above and below) renders as GitHub's video player.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-v3-dark.png">
  <img src="assets/banner-v3-light.png" width="100%" alt="Abhishek Singh. Software engineering, applied AI and system design: applied-AI systems, from system design to the GPU kernels and compilers that make them fast.">
</picture>

<a href="https://abhishek--singh.pages.dev">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/portfolio-dark.png">
    <img src="assets/portfolio-light.png" width="100%" alt="Portfolio site: abhishek--singh.pages.dev">
  </picture>
</a>

# Work & Experience

**Each title opens the detailed project page on my portfolio site.**

## Autonomous Agent Platform with a Secure Control Plane: four connected AI applications

### 01 · [Master Control: Secure Control Plane for Autonomous Agents](https://abhishek--singh.pages.dev/projects/master-control/)<br><sub>Agent orchestration · Python · FastAPI · Kotlin (Android) · signed approvals · Tailscale</sub>
### 02 · [Personal Assistant & Journal: Voice-First Workspace with a Multi-Agent Research Team](https://abhishek--singh.pages.dev/projects/ai-research-agent/)<br><sub>Multi-agent orchestration · Python · Kotlin (Android) · FastAPI · SQLite · Whisper · Gemma 4 (Ollama) · AES-256-GCM</sub>
### 03 · [Operator & Executor: Autonomous Web Agent with Human Approval](https://abhishek--singh.pages.dev/projects/operator-executor/)<br><sub>Autonomous agents · Python · Playwright · Chrome extension · Ollama (Qwen 3.5, Gemma 4) · SQLite</sub>
### 04 · [Engineer & Builder Team: Sandboxed Multi-Agent Coding Team](https://abhishek--singh.pages.dev/projects/engineer-builder-team/)<br><sub>Multi-agent coding · Claude, Codex and Gemini agents · Python bridge · bubblewrap · Landlock · Git</sub>

## Performance, Compilers & Hardware

### 05 · [GPU & CPU Performance Optimization for AI Workloads](https://abhishek--singh.pages.dev/projects/gpu-cpu-performance/)<br><sub>CUDA · Tensor Cores · C++ · OpenMP · AVX2 · NVIDIA Nsight · Intel VTune · Roofline</sub>
### 06 · [Systolic-Array GEMM Hardware Accelerator](https://abhishek--singh.pages.dev/projects/systolic-array-accelerator/)<br><sub>SystemVerilog · Python tiling compiler · cocotb · Verilator · Yosys · OpenROAD</sub>
### 07 · [LLVM 20 Loop Vectorization Analyzer](https://abhishek--singh.pages.dev/projects/llvm-loop-analyzer/)<br><sub>C++ · LLVM 20 compiler plugin · static analysis · lit · FileCheck</sub>

## Supply Chain Traceability & Data Engineering

### 08 · [Supply Chain Event Graph: Item Trace, Batch Recall and Error Detection](https://abhishek--singh.pages.dev/projects/supply-chain-event-graph/)<br><sub>GS1 EPCIS 2.0 · Java 21 · Vert.x · PostgreSQL · Python · dbt · DuckDB · TypeScript</sub>

## Robotics & Engineering Leadership

### 09 · [Vision-Language-Action Robot: Pick-and-Place from Plain English](https://abhishek--singh.pages.dev/projects/vla-pipeline/)<br><sub>Python · NVIDIA Isaac Sim · vision-language models · LoRA · OpenCV · Dobot Magician</sub>
### 10 · [Design Lead & Team Co-Head · DD Robocon 2026 National Finals](https://abhishek--singh.pages.dev/projects/robocon/)<br><sub>Leadership · CAD · mechanism design · fabrication · robot integration · Jan to Jun 2026</sub>
### 11 · [Robotics Builds: Computer Vision, ROS 2 & CAD](#builds)<br><sub>OpenCV · ROS 2 · Gazebo · CAD design (SolidWorks) · ESP32 · MQTT</sub>

### [About Me](#whoami) · [Skills](#stack) · [Contact](#contact)

---

<a id="master-control"></a>

<a href="https://abhishek--singh.pages.dev/projects/master-control/"><picture><source media="(max-width: 700px)" srcset="assets/titles/01-block-tall.svg"><img src="assets/titles/01-block.svg" width="100%" alt="01 · Master Control: Secure Control Plane for Autonomous Agents. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/master-control/)**

- **21 s from a request on the phone to the result**, with one control plane for three agent applications, on the web and in an Android app.
- **0 of about 70 attack requests got through**, by checking identity, age and version of every request.
- **Cryptographically signed approvals** with a fingerprint, each bound to the exact version the user has read.
- **Deterministic by design:** a fixed command allowlist and no AI model in the decision path.

<a href="https://abhishek--singh.pages.dev/projects/master-control/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/master-control-architecture-dark.svg"><img src="assets/media/master-control-architecture.svg" width="100%" alt="System architecture: Android app and web dashboard send requests over a private network to the verifier and the command allowlist, which reach the Assistant, the Operator and the Engineer"></picture></a>

---

<a id="voice-notes"></a>

<a href="https://abhishek--singh.pages.dev/projects/ai-research-agent/"><picture><source media="(max-width: 700px)" srcset="assets/titles/02-block-tall.svg"><img src="assets/titles/02-block.svg" width="100%" alt="02 · Personal Assistant &amp; Journal: Voice-First Workspace with a Multi-Agent Research Team. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/ai-research-agent/)**

Turns speech into structured notes and cited research reports, with AI models that run on the user's own laptop.

- **62 of 62 extracted facts backed by a word-for-word quote**, 0 invented, in 16 test notes, by benchmarking 3 local LLMs.
- **119 s → 29 s from voice to titled note** on the phone (median of 10), by timing every stage and keeping both models on the GPU.
- **5 → 0 research jobs started by mistake** on 36 test phrases, by requiring the model and a fixed rule to agree.
- **Planner, reader, gap-check and writer agents** work in time-limited rounds and deliver a cited PDF report.

<a href="https://abhishek--singh.pages.dev/projects/ai-research-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/voice-notes-architecture-dark.svg"><img src="assets/media/voice-notes-architecture.svg" width="100%" alt="System architecture: phone app, encrypted sync, notes database, worker, local AI models and online services, with numbered scaling bottlenecks"></picture></a>

---

<a id="operator"></a>

<a href="https://abhishek--singh.pages.dev/projects/operator-executor/"><picture><source media="(max-width: 700px)" srcset="assets/titles/03-block-tall.svg"><img src="assets/titles/03-block.svg" width="100%" alt="03 · Operator &amp; Executor: Autonomous Web Agent with Human Approval. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/operator-executor/)**

- **24 of 25 decisions right** with a local model on an 8 GB GPU, by benchmarking three local models.
- **The model proposes, code decides:** a policy engine allows a step, asks the user or refuses it.
- **Works in the user's own signed-in Chrome** after the plan is approved, with proof from the page for each result.
- **62 °C at most** in the first real tasks, by setting rests from the live GPU temperature.

<a href="https://abhishek--singh.pages.dev/projects/operator-executor/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/operator-architecture-dark.svg"><img src="assets/media/operator-architecture.svg" width="100%" alt="System architecture: execution loop, policy engine, local model, Chrome session and evidence store"></picture></a>

---

<a id="engineer"></a>

<a href="https://abhishek--singh.pages.dev/projects/engineer-builder-team/"><picture><source media="(max-width: 700px)" srcset="assets/titles/04-block-tall.svg"><img src="assets/titles/04-block.svg" width="100%" alt="04 · Engineer &amp; Builder Team: Sandboxed Multi-Agent Coding Team. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/engineer-builder-team/)**

- **9 of 9 attempts by an agent to approve its own work were blocked**, by a bridge that rejects every caller from inside the sandbox.
- **Lead agent, workers and a reviewer** from Claude, Codex and Gemini turn an idea into tested code.
- **Two approvals by the user:** the brief before the work and the merge after it.
- **Sandboxed** with bubblewrap and Landlock, around the open-source coordinator Infinitary.

<a href="https://abhishek--singh.pages.dev/projects/engineer-builder-team/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/engineer-architecture-dark.svg"><img src="assets/media/engineer-architecture.svg" width="100%" alt="System architecture: Master Control, API bridge, lead agent, workers and reviewer in a sandbox, and the user's repository"></picture></a>

---

<a id="performance"></a>

<a href="https://abhishek--singh.pages.dev/projects/gpu-cpu-performance/"><picture><source media="(max-width: 700px)" srcset="assets/titles/05-block-tall.svg"><img src="assets/titles/05-block.svg" width="100%" alt="05 · GPU &amp; CPU Performance Optimization for AI Workloads. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/gpu-cpu-performance/)** &nbsp;·&nbsp; **[Code on GitHub](https://github.com/Fe3w/GPU-CPU-Performance-Profiling_and-Optimization)**

- **49.4× faster GPU attention** (51.9 → 1.051 ms) than a naive CUDA kernel, by removing one measured bottleneck at a time.
- **137× faster CPU matrix multiply** than one thread at `-O0` (113× over `-O2`), mostly from blocking and threads (31.4×).
- **16.8× less DRAM traffic saved no time**, and a laptop power cap can reverse results.
- **2 papers:** [project paper](https://drive.google.com/file/d/1XhWOYI6mYyLRbKIm25UFTFQibAgZOgr0/view?usp=sharing), submitted to the journal **Computing and Informatics** (December 2026) · [review paper](https://drive.google.com/file/d/1Iqg1ht8dw_D7Ud5cnDXnYjy3pSv4l__W/view?usp=sharing), under internal review at SIT Pune. <sub>The linked files may be out of date.</sub>

<a href="https://abhishek--singh.pages.dev/projects/gpu-cpu-performance/"><picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="assets/media/gpu-platform-dark.svg"><source media="(max-width: 700px)" srcset="assets/media/gpu-platform.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/media/gpu-platform-dark.svg"><img src="assets/media/gpu-platform.svg" width="100%" alt="Test platform: the laptop's CPU and GPU with their memory levels and measured limits"></picture></a>

---

<a id="accelerator"></a>

<a href="https://abhishek--singh.pages.dev/projects/systolic-array-accelerator/"><picture><source media="(max-width: 700px)" srcset="assets/titles/06-block-tall.svg"><img src="assets/titles/06-block.svg" width="100%" alt="06 · Systolic-Array GEMM Hardware Accelerator. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/systolic-array-accelerator/)** &nbsp;·&nbsp; **[Code on GitHub](https://github.com/Fe3w/systolic-array-gemm-accelerator)**

- **1,000 of 1,000 random matrix multiplies bit-exact** with NumPy in RTL simulation, on an 8×8 int8 array with its own tiling compiler.
- **1.77× fewer cycles** and utilization 0.44 → 0.78, by double buffering.
- **Cycle model exact in 16 of 16 runs**, so a design can be judged before the hardware runs.
- **FPGA and ASIC flows:** 92.89 MHz on Lattice ECP5, 1.05 mm² on SkyWater SKY130 for the array alone (tool estimates).

<p align="center"><a href="https://abhishek--singh.pages.dev/projects/systolic-array-accelerator/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/sysarray-animation-dark.webp"><img src="assets/media/sysarray-animation.webp" width="440" alt="Animation of the 8 by 8 array: weights load from the top, inputs flow in from the left and sums come out at the bottom"></picture></a></p>

<p align="center"><sub><b>The array at work:</b> weights stay in place, inputs flow right, sums flow down</sub></p>

<a href="https://abhishek--singh.pages.dev/projects/systolic-array-accelerator/"><picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="assets/media/sysarray-architecture-dark.svg"><source media="(max-width: 700px)" srcset="assets/media/sysarray-architecture.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/media/sysarray-architecture-dark.svg"><img src="assets/media/sysarray-architecture.svg" width="100%" alt="Accelerator architecture: tiling compiler, controller, DMA, buffers, 8 by 8 array and accumulator"></picture></a>

---

<a id="compilers"></a>

<a href="https://abhishek--singh.pages.dev/projects/llvm-loop-analyzer/"><picture><source media="(max-width: 700px)" srcset="assets/titles/07-block-tall.svg"><img src="assets/titles/07-block.svg" width="100%" alt="07 · LLVM 20 Loop Vectorization Analyzer. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/llvm-loop-analyzer/)** &nbsp;·&nbsp; **[Code on GitHub](https://github.com/Fe3w/Loop-Vectorization-Analyzer)**

- **93.3% agreement with LLVM** (same verdict on 168 of 180 mostly held-out loops, x86-64), from a compiler plugin with 13 rules.
- **13 of 14 suggested fixes** make LLVM vectorize the loop.
- **2.29× faster cholesky** at the same flags (`-O3 -ffast-math`), by an automatic repair pass.
- **Found and reproduced a wrong-result bug in LLVM 20.1.2.** LLVM 21.1.8 no longer has it.

<a href="https://abhishek--singh.pages.dev/projects/llvm-loop-analyzer/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/lva-animation-dark.webp"><img src="assets/media/lva-animation.webp" width="100%" alt="Animation of a loop before and after the suggested change: one value per step, then several values per step"></picture></a>

<p align="center"><sub><b>A loop before and after the suggested change.</b> Steps, not a speed measurement</sub></p>

<a href="https://abhishek--singh.pages.dev/projects/llvm-loop-analyzer/"><picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="assets/media/lva-pipeline-dark.svg"><source media="(max-width: 700px)" srcset="assets/media/lva-pipeline.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/media/lva-pipeline-dark.svg"><img src="assets/media/lva-pipeline.svg" width="100%" alt="How the analyzer works inside clang: rules, diagnosis, repair pass and comparison with LLVM"></picture></a>

---

<a id="supply-chain"></a>

<a href="https://abhishek--singh.pages.dev/projects/supply-chain-event-graph/"><picture><source media="(max-width: 700px)" srcset="assets/titles/08-block-tall.svg"><img src="assets/titles/08-block.svg" width="100%" alt="08 · Supply Chain Event Graph: Item Trace, Batch Recall and Error Detection. Click for the detailed view on my portfolio site"></picture></a>

**[Open the live site](https://supply-chain-event-graph.abhishekp135531.workers.dev/)** &nbsp;·&nbsp; **[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/supply-chain-event-graph/)**

- **94.6% of planted errors found**, with 96.4% of alarms right, by seven SQL rules on synthetic data kept out of tuning.
- **359 of 360 batteries of a faulty batch located**, against 15 from their own scans, by following each phone, case and pallet.
- **0 differences between two implementations** across 85,978 recalled items: a Java 21 service and SQL in the browser, compared by an automated test.
- **Movement map of India:** close a site, block a road or lose a scan in the simulation, and see which packages it holds up.

<p align="center"><a href="https://supply-chain-event-graph.abhishekp135531.workers.dev/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/supply-chain-map-dark.webp"><img src="assets/media/supply-chain-map.webp" width="560" alt="Animation of the movement map: packages move between Indian cities, then a site closes and the packages it holds up turn red"></picture></a></p>

<p align="center"><sub><b>Simulated packages on the map.</b> A site closes, and the packages it holds up turn red</sub></p>

<a href="https://abhishek--singh.pages.dev/projects/supply-chain-event-graph/"><picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="assets/media/supply-chain-architecture-tall-dark.svg"><source media="(max-width: 700px)" srcset="assets/media/supply-chain-architecture-tall.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/media/supply-chain-architecture-dark.svg"><img src="assets/media/supply-chain-architecture.svg" width="100%" alt="System architecture: a Python generator feeds a dbt and DuckDB pipeline and a Java service with PostgreSQL; the website runs its database in the browser, and two tests compare the results"></picture></a>

---

<a id="autonomy"></a>

<a href="https://abhishek--singh.pages.dev/projects/vla-pipeline/"><picture><source media="(max-width: 700px)" srcset="assets/titles/09-block-tall.svg"><img src="assets/titles/09-block.svg" width="100%" alt="09 · Vision-Language-Action Robot: Pick-and-Place from Plain English. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/vla-pipeline/)** &nbsp;·&nbsp; **[Code on GitHub](https://github.com/Fe3w/dobot-vlm-vla-pick-place)**

- **40 s → under 8 s per decision** (timed averages), by distilling leading vision-language models into LoRA fine-tuned local Qwen models.
- **Plain English to a checked move:** the model picks numbered objects, geometry finds the points, NVIDIA Isaac Sim tests the path.
- **Up to 4 models vote** when the wording is unclear. Two must agree before the arm acts.
- **Results are from simulation.** The driver, camera calibration and live detection for a real Dobot were tested on the bench.

<p align="center"><video src="https://github.com/user-attachments/assets/72f1b7c5-dcc6-4cdb-b394-a746c9420f2f" width="760" controls muted></video></p>

<p align="center"><sub><b>Simulation in NVIDIA Isaac Sim:</b> "pick up the green cube and place it next to the cylinder"</sub></p>

<a href="https://abhishek--singh.pages.dev/projects/vla-pipeline/"><picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="assets/media/vla-architecture-dark.svg"><source media="(max-width: 700px)" srcset="assets/media/vla-architecture.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/media/vla-architecture-dark.svg"><img src="assets/media/vla-architecture.svg" width="100%" alt="Architecture: the model decides what to pick, geometry and simulation check the move, then the path goes to the arm's interface"></picture></a>

---

<a id="leadership"></a>

<a href="https://abhishek--singh.pages.dev/projects/robocon/"><picture><source media="(max-width: 700px)" srcset="assets/titles/10-block-tall.svg"><img src="assets/titles/10-block.svg" width="100%" alt="10 · Design Lead &amp; Team Co-Head · DD Robocon 2026 National Finals. Click for the detailed view on my portfolio site"></picture></a>

**[Project page on my portfolio site](https://abhishek--singh.pages.dev/projects/robocon/)**

- **National Finals at IIT Delhi**, one of 39 institutions, after 90/100 in Stage 1.
- **Design Lead:** led about 10 designers through 9 major design iterations of two robots (25 kg and 20 kg).
- **Team Co-Head:** grew the team from 6 to 55 members (35 active daily).
- **Safety factor 2.27** on the scissor lift: a 3,000 N actuator against a 1,320 N worst case.

<a href="https://abhishek--singh.pages.dev/projects/robocon/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/media/robocon-robots-dark.webp"><img src="assets/media/robocon-robots-light.webp" width="100%" alt="CAD models of both robots: R1 with omni wheels and scissor lift, R2 with six-wheel rocker-bogie suspension"></picture></a>

---

<a id="builds"></a>

<picture><source media="(max-width: 700px)" srcset="assets/titles/11-block-tall.svg"><img src="assets/titles/11-block.svg" width="100%" alt="11 · Robotics Builds: Computer Vision, ROS 2 &amp; CAD"></picture>

**[TurtleBot3 code on GitHub](https://github.com/Fe3w/Pepermint_task1_abhishek)**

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
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/12-dark.svg">
  <img src="assets/titles/12-light.svg" width="100%" alt="12 · About Me">
</picture>

**Software Engineer Intern at TraceLink, Pune**, in Product Development. I build **applied-AI systems**, from **system design** to the **GPU kernels and compilers** that make them fast. B.Tech in Robotics & Automation (Honors in **Embedded Systems**, class of 2027) from Symbiosis Institute of Technology, Pune.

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

<details>
<summary><b>Coursework and papers</b></summary>
<br>

- **Core coursework:** Data Structures and Algorithms, Operating Systems, Machine Learning, Deep Learning, Reinforcement Learning, Computer Vision, Probabilistic Robotics, Control Systems, Robotics Operating System, Microcontrollers and Embedded C, Database Management, Data Visualization and Reporting
- **Embedded Systems specialization:** ARM Cortex-M4/M7 architecture (NVIC, MPU, AHB/APB buses), STM32 with an RTOS, CAN
- **Specialization project and papers:** CPU and GPU kernel optimization and Roofline profiling, presented and defended before a review panel; 1 paper submitted to Computing and Informatics (December 2026), 1 under internal review at SIT Pune ([Project paper, final draft](https://drive.google.com/file/d/1XhWOYI6mYyLRbKIm25UFTFQibAgZOgr0/view?usp=sharing) · [Review paper, final draft](https://drive.google.com/file/d/1Iqg1ht8dw_D7Ud5cnDXnYjy3pSv4l__W/view?usp=sharing))
- **B.Tech project:** Vision-Language-Action (VLA) pipeline for robotic pick-and-place on a Dobot Magician ([GitHub & Video](https://github.com/Fe3w/dobot-vlm-vla-pick-place))
- **Areas of focus:** software engineering, system design, applied AI, GPU and CPU performance, compilers, hardware accelerators

</details>

<details>
<summary><b>Courses, certifications and competitions</b> · compilers (Stanford, Cornell), GPU computing (MIT), VLSI, robotics</summary>
<br>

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

</details>

---

<a id="stack"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/13-dark.svg">
  <img src="assets/titles/13-light.svg" width="100%" alt="13 · Skills">
</picture>

| Area | Skills |
|---|---|
| **Languages** | C++ · C · Python · CUDA · SystemVerilog |
| **GPU & CPU performance** | GPU architecture · memory hierarchy · Tensor Cores · OpenMP · AVX2 · NVIDIA Nsight · Intel VTune · Roofline analysis |
| **Compilers** | LLVM · Clang · GCC |
| **Software engineering** | System design & integration · automated testing & reliability · performance profiling · SQLite |
| **Applied AI** | Autonomous agents · multi-agent system design · human approval & sandboxing · AI architecture · model evaluation & grounding · retrieval with citations · local LLMs (Ollama) · Google Cloud integration · Claude Code · Codex |
| **Model optimization** | LoRA fine-tuning · knowledge distillation · quantized inference · vision-language model latency **40 s → under 8 s** |
| **Robotics & simulation** | ROS 2 · Gazebo · NVIDIA Isaac Sim · NVIDIA Isaac Lab · OpenCV |
| **Embedded** | STM32 (ARM Cortex-M) · ESP32 · RTOS · CAN |
| **Tools** | Linux · Git · GitHub Actions · MATLAB/Simulink · SolidWorks · Fusion 360 |

---

<a id="contact"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/titles/14-dark.svg">
  <img src="assets/titles/14-light.svg" width="100%" alt="14 · Contact">
</picture>

<div align="center">

**Always up for a chat about software, AI and system design. Send an email or schedule a Google Meet.**

**Email:** abhishekp135531@gmail.com

<h1 align="center"><a href="https://abhishek--singh.pages.dev">Portfolio site</a> &nbsp;·&nbsp; <a href="https://cal.com/abhishek-singh-w06otz/15-min-intro-call">Schedule a Google Meet</a></h1>

[Email](mailto:abhishekp135531@gmail.com) · [LinkedIn](https://www.linkedin.com/in/abhishek-singh-a2003b287/) · [GitHub](https://github.com/Fe3w) · [LeetCode](https://leetcode.com/u/Abhishek_P_S_/) · [X](https://x.com/Fe3ws_)

`SOFTWARE ENGINEERING · APPLIED AI · SYSTEM DESIGN · GPU & COMPILER PERFORMANCE` · Pune, Maharashtra, IN

<br>

<img src="assets/media/art-umbrella.gif" width="260" alt="Animated glitch-art figure under an umbrella" />

</div>
