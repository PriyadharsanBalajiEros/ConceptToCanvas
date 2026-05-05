<div align="center">
  <h1>🚀 ConceptToCanvas (Project-M)</h1>
  <p><strong>An Autonomous AI-Driven Educational Video Generation Pipeline</strong></p>
</div>

---

## 📖 Overview

**ConceptToCanvas** (formerly Project-M) is an end-to-end automated pipeline designed to transform standard educational textbooks (like NCERT Mathematics PDFs) into high-quality, animated video tutorials. 

Built with a focus on STEM education, the system handles the entire workflow—from parsing complex math equations to final video rendering—with **zero human intervention**.

## ✨ Key Features

- **📄 Intelligent PDF Extraction:** Leverages **Marker** for image-aware parsing. Accurately extracts complex textbook content, mathematical equations, and hierarchical structure into clean JSON.
- **🧠 AI Script Generation:** Uses a local Large Language Model (**Gemma-4-31b-it**) acting as an expert instructional designer to write programmatic animation scripts based on the extracted content.
- **🎬 Automated Animation Rendering:** Utilizes the **Manim** engine (the same math animation engine used by 3Blue1Brown) to render the generated Python scripts into professional-grade educational videos.
- **🔄 Self-Healing Rendering Loop:** Features an autonomous retry mechanism. If a generated Manim script crashes or fails to render, the error logs are fed back to the LLM to debug and fix its own code until a valid video is produced!
- **🔒 Fully Local Processing:** Designed to run entirely on local GPU hardware (CUDA) ensuring data privacy and offline execution.
- **🎛️ Customizable Output:** Supports multiple Manim render qualities (from 480p up to 4K high-definition).

## 🛠️ Technology Stack

- **Extraction:** Marker (Image-aware PDF Parsing)
- **AI / LLM:** Local Hugging Face Models (`gemma-4-31b-it`)
- **Animation:** Manim Community Edition
- **Orchestration:** Python & Bash Scripting

## 🚀 Getting Started

### Prerequisites

- A Linux environment with CUDA support.
- Anaconda / Miniconda installed.
- Local instance of `gemma-4-31b-it` (or equivalent).
- Manim dependencies installed (LaTeX, FFmpeg, etc.).

### Execution

The entire pipeline can be triggered using the provided bash script:

```bash
./run_pipeline.sh <path_to_pdf_or_directory> <gpu_id> <quality> <work_dir>
```

#### Example:

```bash
./run_pipeline.sh /path/to/Maths_Class_12.pdf 0 m ./WorkDir
```

- **GPU ID:** The CUDA device ID to use (e.g., `0`).
- **Quality:** Manim render quality preset (`l`=480p, `m`=720p, `h`=1080p, `p`=1440p, `k`=4K).

## 🧩 Pipeline Architecture

1. **Extraction (Phase 1):** PDF → `Marker Engine` → Structured JSON
2. **Generation (Phase 2):** JSON → `Gemma LLM` → Python Manim Script
3. **Validation & Rendering (Phase 3):** Python Script → `Sanitization` → `Manim Render` → Final `.mp4`
4. **Self-Correction (Loop):** If Phase 3 fails, `Error Traceback` → `Gemma LLM` → Retries Phase 2 (up to 4 attempts)
5. **Cleanup:** Automatically removes intermediate LaTeX and temporary image files.

---
<div align="center">
  <i>Empowering education through autonomous AI and code generation.</i>
</div>
