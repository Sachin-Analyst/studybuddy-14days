# Day 03: Comparing Three Models

*14 Days of AI Agents, organised by Indian Data Club with Codebasics. 23 December 2026.*

---

## Table of Contents

- [Objective](#objective)
- [Open-Weight and Closed Models](#open-weight-and-closed-models)
- [Ollama and Groq](#ollama-and-groq)
- [How to Compare Models](#how-to-compare-models)
- [The LangChain Ecosystem](#the-langchain-ecosystem)
- [What I Built](#what-i-built)
- [Testing](#testing)
- [What Did Not Work](#what-did-not-work)
- [Takeaway](#takeaway)

---

## Objective

Run the same prompts on three models, including one on my own laptop, pick one for StudyBuddy, and make the model easy to switch.

To repeat the steps, see the [follow-along guide](day03-follow-along.md).

---

## Open-Weight and Closed Models

| | Open-weight | Closed |
| --- | --- | --- |
| Examples | Llama, Gemma, Mistral | GPT, Gemini, Claude |
| Access | Can be downloaded | Used through the company's service |
| Where it runs | My laptop or any server | The company's servers |
| Privacy | Prompts can stay with me | Prompts go to the company |
| Who manages it | I do | The company does |

Open-weight does not mean no rules. Each model has its own licence.

All three models I tested are open-weight, including OpenAI's `gpt-oss`.

---

## Ollama and Groq

- **Ollama:** runs a model on my own laptop.
- **Groq:** runs open-weight models in the cloud.

| | Ollama | Groq |
| --- | --- | --- |
| Privacy | Prompts stay on my laptop | Prompts go to Groq |
| Speed | Depends on my laptop | Very fast |
| Cost | Free to run | Free tier with limits, then paid |
| Internet | Only for the download | Always needed |

---

## How to Compare Models

| Check | What it means |
| --- | --- |
| Answer quality | How correct and useful the reply is |
| Speed | How long the reply takes |
| Cost | What the input and output tokens cost |
| Context window | How much text fits in one request |
| Free limits | How many requests are allowed for free |

Today I measured speed and answer quality only.

---

## The LangChain Ecosystem

| Part | What it does |
| --- | --- |
| `langchain-core` | The base parts, such as messages and prompts |
| `langchain` | Builds agents and apps |
| `langchain-groq`, `langchain-ollama` | Connect LangChain to each service |
| LangGraph | Controls the flow of complex agents |
| LangSmith | Tracks and tests each run |

LangChain gives every model the same interface, so I can swap the model without rewriting the app.

---

## What I Built

| File | Purpose |
| --- | --- |
| `daily/day-03/compare.py` | Runs three prompts on three models and times them |
| `studybuddy/llm.py` | `get_llm()` now reads `LLM_PROVIDER` and returns the right model |
| `.env.example` | Added `LLM_PROVIDER` |
| `requirements.txt` | Added `langchain-ollama` |

---

## Testing

### Three prompts, three models

1. "Explain what a SQL JOIN is to a beginner in 3 lines."
2. "Summarise the difference between AI, ML and generative AI in 3 bullets."
3. "Write one multiple-choice question on Python functions, with the answer."

| Prompt | Model | Time (s) | Quality (1-5) |
| --- | --- | --- | --- |
| 1. Explain SQL JOIN | gpt-oss-120b (Groq, large) | 1.0 | 5 |
| 1. Explain SQL JOIN | gpt-oss-20b (Groq, small) | 1.5 | 4 |
| 1. Explain SQL JOIN | llama3.2 (local) | 11.6 | 4 |
| 2. AI vs ML vs GenAI | gpt-oss-120b (Groq, large) | 1.0 | 5 |
| 2. AI vs ML vs GenAI | gpt-oss-20b (Groq, small) | 0.9 | 5 |
| 2. AI vs ML vs GenAI | llama3.2 (local) | 8.8 | 4 |
| 3. Python quiz question | gpt-oss-120b (Groq, large) | 0.8 | 5 |
| 3. Python quiz question | gpt-oss-20b (Groq, small) | 1.0 | 5 |
| 3. Python quiz question | llama3.2 (local) | 3.7 | 3 |

### Average

| Model | Time (s) | Quality (1-5) |
| --- | --- | --- |
| gpt-oss-120b | 0.9 | 5.0 |
| gpt-oss-20b | 1.1 | 4.7 |
| llama3.2 | 8.0 | 3.7 |

**My pick for StudyBuddy:** gpt-oss-120b on Groq. It had the best answers and took about 1 second each time.

This was one run for each prompt, and the quality scores are my own judgement, so it is an observation, not a rule.

### The switch

| `LLM_PROVIDER` | Reply to "Say hello" |
| --- | --- |
| `groq` | `ChatGroq -> Hello! 👋 How can I assist you today?` |
| `ollama` | `ChatOllama -> Hello!` |

---

## What Did Not Work

| Problem | What fixed it |
| --- | --- |
| The Ollama install command could not connect | Used the Windows installer instead |
| `compare.py` ran but showed nothing | The file was empty, so I pasted the code and saved it |
| `git push` was rejected | Ran `git pull --rebase` first, then pushed |

---

## Takeaway

> The best model depends on what you need: speed, quality or privacy.
