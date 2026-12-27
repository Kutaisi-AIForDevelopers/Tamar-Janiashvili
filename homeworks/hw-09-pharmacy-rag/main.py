from rag import answer, build_chunks

DEBUG = True  # True: აჩვენებს ნაპოვნ წესებს; მომხმარებლისთვის იყოს False

chunks = build_chunks()
print("აფთიაქი „ალიანსი“. დასასრულებლად აკრიფეთ exit")

while True:
    question = input("\nკითხვა: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue
    print(answer(question, chunks, debug=DEBUG))
