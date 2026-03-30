import os
from typing import Optional

import gradio as gr
from dotenv import load_dotenv
from ollama import Client, ResponseError


load_dotenv()

# Assignment model choice: coding assistant
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "codellama:7b-instruct")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")

SYSTEM_PROMPT = (
    "You are a specialized local coding assistant. "
    "Generate clear, correct, runnable code with brief explanations. "
    "When asked for functions, include docstrings and small usage examples."
)


def build_client() -> Client:
    return Client(host=OLLAMA_HOST)


def generate_code(user_prompt: str, model_name: str) -> str:
    prompt = (user_prompt or "").strip()
    model = (model_name or "").strip() or DEFAULT_MODEL

    if not prompt:
        return "Please enter a prompt."

    try:
        client = build_client()
        response = client.chat(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            options={
                "temperature": 0.2,
                "num_predict": 700,
            },
        )
        return response["message"]["content"]
    except ResponseError as err:
        if "model" in str(err).lower() and "not found" in str(err).lower():
            return (
                f"Model '{model}' not found in Ollama.\\n"
                f"Run: ollama pull {model}"
            )
        return f"Ollama response error: {err}"
    except Exception as err:  # noqa: BLE001
        return (
            "Could not connect to Ollama. Ensure Ollama is running at "
            f"{OLLAMA_HOST}.\\nError: {err}"
        )


def quick_health_check(model_name: Optional[str]) -> str:
    model = (model_name or "").strip() or DEFAULT_MODEL

    try:
        client = build_client()
        client.show(model)
        return f"Connected. Model '{model}' is available."
    except ResponseError as err:
        if "not found" in str(err).lower():
            return (
                f"Connected to Ollama, but model '{model}' is missing. "
                f"Run: ollama pull {model}"
            )
        return f"Connected, but received an error: {err}"
    except Exception as err:  # noqa: BLE001
        return f"Cannot reach Ollama at {OLLAMA_HOST}. Error: {err}"


with gr.Blocks(title="Local Coding Assistant") as demo:
    gr.Markdown("# Local AI Coding Assistant")
    gr.Markdown(
        "Runs fully local via Ollama. Optimized for code generation tasks."
    )

    with gr.Row():
        model_input = gr.Textbox(
            label="Model Name",
            value=DEFAULT_MODEL,
            placeholder="e.g., codellama:7b-instruct",
        )
        check_btn = gr.Button("Check Ollama / Model", variant="secondary")

    health_output = gr.Textbox(
        label="Status",
        interactive=False,
    )

    prompt_input = gr.Textbox(
        label="Your Coding Prompt",
        lines=8,
        placeholder="Ask for a function, script, refactor, tests, or debugging help...",
    )

    generate_btn = gr.Button("Generate", variant="primary")

    answer_output = gr.Textbox(
        label="Assistant Output",
        lines=18,
        show_copy_button=True,
    )

    check_btn.click(
        fn=quick_health_check,
        inputs=[model_input],
        outputs=[health_output],
    )

    generate_btn.click(
        fn=generate_code,
        inputs=[prompt_input, model_input],
        outputs=[answer_output],
    )


if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
