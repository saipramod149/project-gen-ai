import gradio as gr
from transformers import pipeline, set_seed

# Simple GPT-2 text generation pipeline
generator = pipeline("text-generation", model="gpt2")

def generate_text(prompt, max_length=100, temperature=1.0, seed=42):
    if not prompt or prompt.strip() == "":
        return "Please enter a prompt."
    set_seed(int(seed))
    outputs = generator(prompt, max_length=int(max_length), do_sample=True, temperature=float(temperature), num_return_sequences=1)
    return outputs[0]['generated_text']

title = "Simple GPT-2 Text Generator"
description = "A beginner-friendly demo that generates text continuations from a prompt using GPT-2. Use the sliders to control length and creativity (temperature)."

demo = gr.Interface(
    fn=generate_text,
    inputs=[
        gr.components.Textbox(lines=3, label="Prompt", placeholder="Write a sentence or two to start..."),
        gr.components.Slider(minimum=20, maximum=300, step=1, label="Max length", value=100),
        gr.components.Slider(minimum=0.1, maximum=2.0, step=0.1, label="Temperature", value=1.0),
        gr.components.Number(label="Seed (integer)", value=42)
    ],
    outputs="text",
    examples=[
        ["Once upon a time in a small village," , 100, 0.9, 42],
        ["The future of AI will be shaped by", 120, 1.2, 7],
        ["In a distant galaxy far beyond our solar system,", 150, 1.0, 2025]
    ],
    title=title,
    description=description,
    allow_flagging="never"
)

if __name__ == '__main__':
   demo.launch(share=True)
