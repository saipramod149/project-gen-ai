# genai-text-generator

A beginner-friendly Generative AI project using **GPT-2** and **Gradio**.  
This repository demonstrates how to create a simple web UI for text generation and is ready to upload to GitHub or deploy to Hugging Face Spaces.

---

## Files included
- `app.py` — Gradio app that runs a GPT-2 text generation demo.
- `requirements.txt` — Python dependencies.
- `README.md` — This file.
- `.gitignore` — Common ignores for Python projects.

---

## Quick start (local)

1. Create a Python virtual environment (recommended):
```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate    # Windows (PowerShell)
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
python app.py
```

The Gradio app will open in your browser at `http://127.0.0.1:7860` by default.

> **Notes**
> - Running GPT-2 locally requires a machine with a compatible CPU; GPU is faster but optional.
> - On a low-memory machine, consider using smaller models (e.g., `distilgpt2`) by editing `app.py`'s pipeline model name.

---

## Deploying to Hugging Face Spaces
1. Create a new Space on Hugging Face (choose `Gradio`).
2. Connect your GitHub repo or push these files directly to the Space's repo.
3. Make sure `requirements.txt` is present. The Space will install dependencies and run `app.py`.

---

## Deploying to GitHub
Initialize and push:
```bash
git init
git add .
git commit -m "Initial commit - GPT-2 Gradio demo"
git branch -M main
git remote add origin https://github.com/yourusername/genai-text-generator.git
git push -u origin main
```

---

## Optional improvements / next steps
- Replace `gpt2` with `distilgpt2` for a lighter model.
- Add a prompt template, better UI, or examples.
- Add a LICENSE (e.g., MIT) and badges in README.
- Add a simple Dockerfile for reproducible deployment.

---

## Troubleshooting
- If `torch` installation fails on your platform, follow the official PyTorch instructions: https://pytorch.org/get-started/locally/
- If Gradio does not open automatically, check the terminal output for the local URL.

---

Made for you — ready to upload. 🚀
