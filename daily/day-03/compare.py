import time
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "gpt-oss-120b (Groq, large)": ChatGroq(model="openai/gpt-oss-120b"),
    "gpt-oss-20b (Groq, small)": ChatGroq(model="openai/gpt-oss-20b"),
    "llama3.2 (local)": ChatOllama(model="llama3.2"),
}

prompts = [
    "Explain what a SQL JOIN is to a beginner in 3 lines.",
    "Summarise the difference between AI, ML and generative AI in 3 bullets.",
    "Write one multiple-choice question on Python functions, with the answer.",
]

models["llama3.2 (local)"].invoke("Hi")  # loads the model before timing

rows = ["| Prompt | Model | Time (s) | Quality (1-5) |", "|---|---|---|---|"]
for number, prompt in enumerate(prompts, 1):
    for name, model in models.items():
        start = time.time()
        answer = model.invoke(prompt).content
        seconds = time.time() - start
        print(f"\n--- Prompt {number} | {name} | {seconds:.1f}s ---\n{answer}")
        rows.append(f"| {number} | {name} | {seconds:.1f} | |")

Path(__file__).with_name("day03.md").write_text("\n".join(rows), encoding="utf-8")