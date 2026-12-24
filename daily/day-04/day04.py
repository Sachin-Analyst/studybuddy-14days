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