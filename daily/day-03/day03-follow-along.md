# Day 03: Follow Along With Me

These are the steps I took on Windows with VS Code, as a beginner. Follow them in order. Notes on the ideas are in [day03.md](day03.md).

---

## Before You Start

- The project from [Day 2](../day-02/day02-follow-along.md), with your Groq key in `.env`
- About 2 GB of free space for the local model

---

## Step 1: Install Ollama

1. Download the Windows installer from [ollama.com/download](https://ollama.com/download).
2. Run it, then close and reopen VS Code.
3. Check it:

```
ollama --version
```

**You should see:** a version number. I had 0.40.25.

---

## Step 2: Download and test a local model

```
ollama pull llama3.2
ollama run llama3.2 "Say hello"
```

**You should see:** `success`, then a greeting.

The first reply can be slow, because the model is loading into memory.

---

## Step 3: Install the package

Open your project folder in VS Code and activate the environment:

```
.venv\Scripts\activate
pip install langchain-ollama
```

**You should see:** `Successfully installed`.

Add `langchain-ollama` on a new line in `requirements.txt`.

---

## Step 4: Compare three models

Create `daily/day-03/compare.py`:

```python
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

Path(__file__).with_name("results.md").write_text("\n".join(rows), encoding="utf-8")
```

Press **Ctrl + S**, then run it:

```
python daily/day-03/compare.py
```

**You should see:** nine answers, each with its time. The screen stays blank while the local model loads.

If nothing appears at all, the file may be empty. Check that you saved it.

---

## Step 5: Score the answers

1. Open `daily/day-03/results.md`.
2. Read each answer in the terminal and give it a score from 1 to 5.
3. Pick one model for your project and write why.

Running the script again replaces this file, so score after your last run.

---

## Step 6: Add the switch

In `.env`, add this line below your key:

```
LLM_PROVIDER=groq
```

Add the same line to `.env.example`, but never your real key.

Replace the code in `studybuddy/llm.py`:

```python
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    """Return the chat model chosen by LLM_PROVIDER in .env (groq or ollama)."""
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
    if provider == "ollama":
        return ChatOllama(model="llama3.2", temperature=temperature)

    raise ValueError(f"LLM_PROVIDER must be 'groq' or 'ollama', not '{provider}'")
```

---

## Step 7: Test the switch

```
python -c "from studybuddy.llm import get_llm; m = get_llm(); print(type(m).__name__, '->', m.invoke('Say hello').content)"
```

**You should see:** `ChatGroq ->` and a greeting.

Change `.env` to `LLM_PROVIDER=ollama`, save, and run it again.

**You should see:** `ChatOllama ->` and a greeting.

Then set `.env` back to the one you picked.

---

## Step 8: Push

```
git pull
git add .env.example requirements.txt studybuddy/llm.py daily/day-03
git status
```

**Check:** `.env` must **not** appear in `git status`.

```
git commit -m "Day 03: compare models and add provider switch"
git push
```

**You should see:** `main -> main`.

---

## Step 9: Share it

Post your comparison table, the model you picked and why. Tag Indian Data Club and Codebasics and add the challenge hashtag.
