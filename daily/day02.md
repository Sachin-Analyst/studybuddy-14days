# Day 02: First LLM Call with LangChain

*14 Days of AI Agents, organised by Indian Data Club with Codebasics. 22 December 2026.*

---

## Table of Contents

- [Objective](#objective)
- [Virtual Environment](#virtual-environment)
- [LangChain and the LLM API](#langchain-and-the-llm-api)
- [Messages](#messages)
- [Settings](#settings)
- [What I Built](#what-i-built)
- [Testing](#testing)
- [What Did Not Work](#what-did-not-work)
- [Takeaway](#takeaway)

---

## Objective

Set up a Python project, make my first call to a large language model (LLM) from code, and see how the system message and temperature change the reply.

To repeat the steps, see the [follow-along guide](follow-along.md).

---

## Virtual Environment

A **virtual environment** is a private box of packages for one project, so projects do not interfere with each other.

`python -m venv .venv` creates it in a `.venv` folder inside the project.

---

## LangChain and the LLM API

- **LangChain:** an open-source framework that gives one standard interface to many models and tools.
- **LLM API:** a web request sent to an AI service.
- **API key:** a password that identifies your account. It stays in a `.env` file, which Git is told to ignore.

I used **Groq** as the AI service, with the model `openai/gpt-oss-120b`.

---

## Messages

| Message | What it does |
| --- | --- |
| System | Sets the model's role and rules |
| Human | My question |
| AI | The model's reply |

The model keeps no memory between requests. A chat seems to remember because earlier messages are sent again each time.

---

## Settings

| Setting | What it controls |
| --- | --- |
| Model name | Which model answers |
| Temperature | How varied the reply is. 0 is steady, higher is more creative |
| Max tokens | The longest reply allowed. I did not set it today |

---

## What I Built

| File | Purpose |
| --- | --- |
| `starter.py` | First LLM call |
| `challenge.py` | Three roles and two temperatures |
| `studybuddy/llm.py` | `get_llm()`, which returns the chat model |
| `.env.example` | The key name, without the key |
| `.gitignore` | Keeps `.env`, `.venv/` and `__pycache__/` out of Git |
| `requirements.txt` | Packages the project needs |
| `daily/day02.md` | Short note for the day |

---

## Testing

I asked one question every time: **"Explain what an LLM is in 3 short lines."**

### First reply

> - An LLM (Large Language Model) is a computer program trained on huge amounts of text.
> - It learns patterns in language so it can predict and generate words that make sense.
> - You can talk to it like a chatbot, and it helps with writing, answering questions, and more.

### Three roles, temperature 0.3

| Role | First line of the reply |
| --- | --- |
| Patient teacher | "a computer program that learns to predict the next word in a sentence" |
| Strict examiner | "a neural-network AI trained on massive text data" |
| Cricket friend | "like a veteran batsman who's studied every scorecard and can guess the next shot" |

### Cricket friend, temperature 0 and 1

| Temperature | What I saw |
| --- | --- |
| 0 | Stayed close to the batsman example |
| 1 | Brought in a coach, bowler and fielder, with longer lines |

This was one run at each setting, so it is an observation, not a rule.

---

## What Did Not Work

| Problem | What I did |
| --- | --- |
| The starter code's model, `llama-3.3-70b-versatile`, was shut down for free accounts on 16 August 2026 | Changed it to `openai/gpt-oss-120b` ([Groq changelog](https://console.groq.com/docs/changelog)) |
| `pip install` failed with `metadata-generation-failed` | Updated pip and ran the install again, which worked |
| `ModuleNotFoundError: No module named 'studybuddy'` | Checked the folder name and location, then ran the test again, which worked |
| `.env.example` and `requirements.txt` were empty on GitHub | Saved both files, then committed and pushed again |

---

## Takeaway

> The system message changes how the model answers.
