# Day 02: Follow Along With Me

These are the steps I took on Windows with VS Code, as a beginner. Follow them in order. Notes on the ideas are in [day02.md](day02.md).

---

## Before You Start

- Python (I had 3.13.0)
- VS Code
- Git (I had 2.50.1)
- A free [Groq](https://console.groq.com/keys) account
- A GitHub repository (mine already had Day 1)

---

## Step 1: Open the project

1. Make a folder, for example `studybuddy-challenge`.
2. In VS Code, click **File > Open Folder** and choose it.
3. Click **Terminal > New Terminal**.
4. Check Python:

```
python --version
```

**You should see:** a version number.

---

## Step 2: Create the virtual environment

```
python -m venv .venv
```

Wait for the `>` line to return. No message is normal.

```
.venv\Scripts\activate
```

**You should see:** `(.venv)` at the start of the line.

A small sparkle icon next to the cursor is VS Code's AI helper, not an error.

---

## Step 3: Install the packages

```
pip install langchain langchain-groq python-dotenv
```

**You should see:** `Successfully installed`.

If it fails with `metadata-generation-failed`, update pip and try again:

```
python -m pip install --upgrade pip
```

---

## Step 4: Save your API key

1. Create a key at [console.groq.com/keys](https://console.groq.com/keys).
2. In the main folder, create a file named `.env`:

```
GROQ_API_KEY=paste_your_key_here
```

3. Press **Ctrl + S**.

Never share this key or show it in a screenshot.

---

## Step 5: Make your first LLM call

Create `starter.py`:

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print(reply.content)
```

Run it:

```
python starter.py
```

**You should see:** a three-line answer. Your wording may differ.

---

## Step 6: Try three roles and two temperatures

Create `challenge.py`:

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain what an LLM is in 3 short lines."

roles = {
    "Patient teacher": "You are a patient teacher for absolute beginners.",
    "Strict examiner": "You are a strict examiner.",
    "Cricket friend": "You are a friend who explains everything with cricket examples.",
}

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

for name, role in roles.items():
    reply = llm.invoke([("system", role), ("human", question)])
    print(f"\n--- {name} ---")
    print(reply.content)

for temp in [0, 1]:
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=temp)
    reply = llm.invoke([("system", roles["Cricket friend"]), ("human", question)])
    print(f"\n--- Cricket friend, temperature {temp} ---")
    print(reply.content)
```

Run it:

```
python challenge.py
```

**You should see:** five answers. Compare the roles, then temperature 0 with 1.

---

## Step 7: Create `get_llm()`

Create a folder named `studybuddy` (small letters) and a file `llm.py` inside it:

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    """Return the chat model."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
```

Test it from the main folder:

```
python -c "from studybuddy.llm import get_llm; print(get_llm().invoke('Say hi').content)"
```

**You should see:** a greeting.

---

## Step 8: Add the project files

Create these in the main folder.

`.gitignore`

```
.env
.venv/
__pycache__/
```

`.env.example` (never your real key)

```
GROQ_API_KEY=your-key-here
```

`requirements.txt`

```
langchain
langchain-groq
python-dotenv
```

Press **Ctrl + S** in every file. An unsaved file is pushed empty.

`daily/day02.md` (type the `/` and VS Code makes the folder too)

```markdown
# Day 2: First LLM call with LangChain

**Takeaway:** The system message changes how the model answers.

**Temperature:** At 0, the cricket answer stayed close to the earlier batsman example. At 1, it brought in a coach, bowler and fielder, with longer lines.
```

---

## Step 9: Connect the folder to GitHub

This is for a repository that already has files. Use your own repository address.

Run one line at a time:

```
git init -b main
git remote add origin https://github.com/Sachin-Analyst/studybuddy-14days.git
git fetch origin
git reset origin/main
git restore README.md LICENSE data daily/day-01
git status
```

The `git restore` line brings my Day 1 files into the folder. List your own files there.

**Check:** `.env` and `.venv` must **not** appear in `git status`.

---

## Step 10: Push

```
git add .env.example .gitignore challenge.py daily/day02.md requirements.txt starter.py studybuddy
git commit -m "Add Day 2: first LLM call with LangChain"
git push -u origin main
```

**You should see:** `main -> main`.

Upload with these commands, not by dragging the folder onto GitHub, because the website upload ignores `.gitignore`.

---

## Step 11: Share it

Post a screenshot of your first reply and the funniest of the answers. Tag Indian Data Club and Codebasics and add the challenge hashtag.
