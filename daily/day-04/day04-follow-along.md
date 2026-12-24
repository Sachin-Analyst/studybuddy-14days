# Day 04: Follow Along With Me

These are the steps I took on Windows with VS Code, as a beginner. Follow them in order. Notes on the ideas are in [day04.md](day04.md).

---

## Before You Start

- The project from [Day 3](../day-03/day03-follow-along.md), with `get_llm()` working in `studybuddy/llm.py`
- Your Groq key and `LLM_PROVIDER` in `.env`

---

## Step 1: Open the project

Open your project folder in VS Code, then open a terminal and run:

```
.venv\Scripts\activate
git pull --rebase
```

**You should see:** `(.venv)` at the start of the line.

---

## Step 2: Create the chains

Create `studybuddy/chains.py`, next to `llm.py`:

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Step 1: explain the topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are StudyBuddy. You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
explain_chain = explain_prompt | llm | StrOutputParser()

# Step 2: turn the explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
```

Press **Ctrl + S**.

The `lambda` line puts the explanation into the `{text}` blank of the second prompt.

---

## Step 3: Check the file is in the right place

```
dir studybuddy
```

**You should see:** both `chains.py` and `llm.py`.

I missed this at first. My `chains.py` was in the main folder, so Python could not find it.

---

## Step 4: Create the test

Create `daily/day-04/day04.py`:

```python
from studybuddy.chains import explain_chain, study_chain

# Test 1: same topic, three levels
for level in ["school", "college", "professional"]:
    print(f"\n=== {level} ===")
    print(explain_chain.invoke({"level": level, "topic": "SQL joins"}))

# Test 2: three topics with batch
names = ["SQL joins", "star schema", "DAX measures"]
topics = [{"level": "college", "topic": n} for n in names]

results = study_chain.batch(topics, config={"max_concurrency": 1})
for name, result in zip(names, results):
    print(f"\n=== {name} ===")
    print(result)
```

Press **Ctrl + S**. You can change the three topics to your own subject.

---

## Step 5: Run it

Run this from the main project folder:

```
python -m daily.day-04.day04
```

**You should see:** three explanations of SQL joins, then three revision points for each topic.

If you see `No module named 'studybuddy.chains'`, go back to Step 3.

---

## Step 6: Read the answers

1. Compare the three levels. Is the school answer really simple?
2. Check the revision points against what you know. The model can be wrong.
3. Save one good set of revision points for your post.

---

## Step 7: Push

```
git add studybuddy/chains.py daily/day-04
git status
```

**Check:** `.env` must **not** appear in `git status`.

```
git commit -m "Day 04: prompt templates and first chain"
git pull --rebase
git push
```

**You should see:** `main -> main`.

If it says `Could not connect to server`, check your internet and run `git push` again. Your commit is already saved.

---

## Step 8: Share it

Post a diagram of your two-step chain and the revision points it made. Tag Indian Data Club and Codebasics and add the challenge hashtag.
