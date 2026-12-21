# Day 01: What is an AI Agent?

*14 Days of AI Agents, organised by Indian Data Club with Codebasics. 21 December 2026.*

---

## Table of Contents

- [Objective](#objective)
- [AI Agent vs Chatbot](#ai-agent-vs-chatbot)
- [AI, ML, DL and Gen AI](#ai-ml-dl-and-gen-ai)
- [How an LLM Works](#how-an-llm-works)
- [A Short History](#a-short-history)
- [Testing a Chatbot](#testing-a-chatbot)
- [Takeaway](#takeaway)

---

## Objective

Understand what an AI agent is, where Generative AI fits inside AI, and how a large language model (LLM) works.

---

## AI Agent vs Chatbot

An **AI agent** understands a goal, decides the steps and carries them out using tools.

A **chatbot** lets people ask questions or request tasks in text, without carrying out multi-step work on its own.

| Feature | Chatbot | AI agent |
| --- | --- | --- |
| Purpose | Answers questions | Completes multi-step tasks |
| Autonomy | Needs input at every turn | Takes steps on its own |
| Planning | One prompt at a time | Breaks a goal into smaller tasks |
| Tools | Mostly replies with text | Connects to APIs, databases and apps |
| Memory | Little to none | Short-term and long-term |

---

## AI, ML, DL and Gen AI

![My drawing of the AI, ML, DL and Gen AI circles](day01-circles.jpg)

Each one sits inside the next: **Gen AI → DL → ML → AI**. The agent sits on top of them.

| Field | What it is | On my paper | More examples |
| --- | --- | --- | --- |
| Artificial Intelligence | Systems that do tasks needing human-like intelligence | Chess program with rules written by a programmer | Route planning, voice assistants |
| Machine Learning | Learns patterns from data | Song suggestions, spam filter | Product and film recommendations |
| Deep Learning | Uses many-layer neural networks | Face unlock on a phone | Self-driving cars |
| Generative AI | Creates new content from prompts | Film review by a chatbot, recipe from a photo | ChatGPT, DALL·E |

---

## How an LLM Works

An LLM predicts the next **token**, one token at a time.

- *Token:* a word, part of a word or punctuation. In English, 100 tokens is about 75 words.
- *Context window:* the most tokens a model can read in one request. It works like short-term memory.
- *Hallucination:* a confident answer that is false, because the model predicts likely text and does not check the truth.

### How Models Are Trained

| Step | Name | What happens |
| --- | --- | --- |
| 1 | Pre-training | The model learns to predict the next token from huge amounts of text |
| 2 | Instruction tuning | It learns to follow requests from example prompts and answers |
| 3 | Human feedback (RLHF) | It is adjusted to give more helpful and safer answers |

---

## A Short History

- **2019:** OpenAI releases GPT-2
- **2020:** GPT-3 scales the same idea much further
- **2022:** ChatGPT brings LLMs to everyday users
- **Since then:** models handle images and voice, and some are built for step-by-step reasoning

| Type | Meaning | Examples |
| --- | --- | --- |
| Open-weight | The model can be downloaded and run yourself | Llama, Gemma, Mistral |
| Closed | Used through the company's app or API | GPT, Gemini, Claude |

---

## Testing a Chatbot

I asked questions about my college and the IPL, with web search on.

| What I asked | Did it show right? |
| --- | --- |
| Who is my college principal? | Not clear. It gave several names. |
| Which players did CSK take in the mini auction? | No. It described the December 2025 auction, not the latest one. It showed right when I asked for the recent one. |
| Who owns RCB now? | Yes |
| How many clubs and forums are in my college? | Yes, mostly |
| What is the recent Guinness record by PSG institutions? | Yes |
| Which research papers has my professor written? | Yes |

---

## Takeaway

> An answer can be factually accurate and still be wrong if it comes from an older period.
