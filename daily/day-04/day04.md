# Day 04: Prompt Templates and My First Chain

*14 Days of AI Agents, organised by Indian Data Club with Codebasics. 24 December 2026.*

---

## Table of Contents

- [Objective](#objective)
- [Prompt Templates](#prompt-templates)
- [Chains and the Pipe](#chains-and-the-pipe)
- [Workflow and Agent](#workflow-and-agent)
- [Invoke and Batch](#invoke-and-batch)
- [What I Built](#what-i-built)
- [Testing](#testing)
- [What Did Not Work](#what-did-not-work)
- [Takeaway](#takeaway)

---

## Objective

Build my first AI workflow: explain a topic at a chosen level, then turn that explanation into three revision points.

To repeat the steps, see the [follow-along guide](day04-follow-along.md).

---

## Prompt Templates

A prompt template is a prompt with blanks that I fill in from code.

```
Explain {topic} to a {level} learner.
```

| Blank | Example values |
| --- | --- |
| `{topic}` | SQL joins, star schema, DAX measures |
| `{level}` | school, college, professional |

I write the prompt once and reuse it for any topic.

---

## Chains and the Pipe

The pipe joins steps into one chain. The output of each step goes into the next. This syntax is called LCEL (LangChain Expression Language).

```
prompt | model | parser
```

| Step | What it does |
| --- | --- |
| Prompt | Fills in the blanks |
| Model | Writes the reply |
| Parser (`StrOutputParser`) | Turns the AI message into plain text |

---

## Workflow and Agent

In a workflow I decide the steps in advance; in an agent the model decides what to do next.

| | Workflow | Agent |
| --- | --- | --- |
| Who decides the steps | I do | The model does |
| Path | Same every time | Can change each time |
| Good for | Tasks with known steps | Tasks where the steps are not known |

Today's `study_chain` is a workflow.

---

## Invoke and Batch

| Method | What it does |
| --- | --- |
| `.invoke()` | Runs the chain on one input |
| `.batch()` | Runs the chain on a list of inputs |

I set `max_concurrency` to 1, so the topics run one at a time. This helps to stay within free limits.

---

## What I Built

```
topic + level  →  explain  →  3 revision points
```

| File | Purpose |
| --- | --- |
| `studybuddy/chains.py` | Holds `explain_chain` and `study_chain`, with the prompts inside the templates |
| `daily/day-04/day04.py` | Tests both chains |

---

## Testing

### One topic, three levels

I ran `explain_chain` on "SQL joins" at each level.

| Level | What came back |
| --- | --- |
| school | A table of 5 joins, with a picture idea for each |
| college | 5 joins, including self-join, and a syntax pattern |
| professional | 7 joins, including self-join and natural join |

### Three topics with `.batch()`

I ran `study_chain` on SQL joins, star schema and DAX measures. Each one gave three revision points.

The output for **star schema**:

- **Star schema layout** – a central **fact table** (large, additive measures) surrounded by denormalized **dimension tables** (one-row-per-entity descriptive attributes), forming a "star" shape.
- **Fact table** – holds numeric metrics (e.g., sales amount, quantity) plus foreign keys that link to each dimension.
- **Dimension tables** – smaller, denormalized tables (Customer, Product, Time, Region, etc.) that describe the facts, enabling fast, simple joins for slicing-and-dicing.

### What I noticed

- The school answer still used terms like "Cartesian product". The word "school" alone was not enough, so the prompt should say what that level means.
- The DAX answer said a measure reacts to row context. On its own, a measure responds to filter context, so the answers still need checking.

---

## What Did Not Work

| Problem | What fixed it |
| --- | --- |
| `No module named 'studybuddy.chains'` | `chains.py` was in the main folder, so I created it inside `studybuddy` |
| `git push` could not connect to GitHub | It was a network problem, so I pushed again once the connection worked |
| `git push` was rejected | Ran `git pull --rebase` first, then pushed |

---

## Takeaway

> A chain breaks one big task into small steps, and I decide the order.
