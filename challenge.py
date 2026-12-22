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