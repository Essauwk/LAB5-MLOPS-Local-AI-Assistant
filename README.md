# Local AI Coding Assistant (Ollama + Gradio)

This project is a **local coding assistant** that runs entirely on your machine using:
- **Ollama** for local model inference
- **Gradio** for a custom web interface

## 1) Chosen Model

This implementation uses a **coding model**:
- Final model name: `codellama:7b-instruct`

You can change the model later with the `OLLAMA_MODEL` environment variable.

## 2) Project Structure

- `app/main.py` - Gradio app and Ollama integration
- `requirements.txt` - Python dependencies

## 3) Setup

### A. Install and run Ollama

1. Install Ollama from: https://ollama.com/download
2. Pull the selected model:

```powershell
ollama pull codellama:7b-instruct
```

3. Confirm model is available:

```powershell
ollama list
```

### B. Set up Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### C. Run the app

```powershell
python app/main.py
```

Open the Gradio URL shown in terminal (usually `http://127.0.0.1:7860`).

## 4) How To Use

1. Keep default model as `codellama:7b-instruct`.
2. Enter a coding request, for example:
   - "Write a Python function that validates email format using regex and include tests."
3. Click **Generate**.
4. The model response appears in the output panel.

## 5) Assignment Deliverables Checklist

- [ ] Public GitHub repository link with all files
- [x] `app/main.py` implemented
- [ ] Screenshot of working Gradio app showing:
  - a prompt entered
  - successful function generation from the chosen model

## 6) Suggested Screenshot Prompt

Use this prompt in your app for the screenshot:

"Generate a Python function `fibonacci(n)` that returns a list of Fibonacci numbers up to n terms, include docstring and 3 quick test calls."
