from rag import answer, build_chunks

chunks = build_chunks()  # ერთხელ, ციკლამდე
print("ნაჭრების რაოდენობა:", len(chunks))  # 10

while True:
    question = input("\nკითხვა: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue
    print(answer(question, chunks))
