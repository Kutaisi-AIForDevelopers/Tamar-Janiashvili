from documents import DOCUMENTS
from search import client, find_chunks

INSTRUCTIONS = """You are a store assistant.
Answer in Georgian, in one or two short sentences.
Use only the context. Do not add facts the customer did not ask about.
Include exceptions that apply to the question.
If the context does not contain the answer, say only that the store documents have no information about it.
When you give an answer, end with a new line: წყარო: <source name>"""


def split_text(text, size=60):
    # ამოცანა 1ა: აბრუნებს ტექსტის ნაჭრების სიას
    words = text.split()
    chunks = []
    for start in range(0, len(words), size):
        piece = words[start:start + size]
        chunks.append(" ".join(piece))
    return chunks


def build_chunks():
    # ამოცანა 1ბ: აბრუნებს ხუთივე დოკუმენტის ნაჭრებს, თითოს თავისი წყაროთი
    chunks = []
    for document in DOCUMENTS:
        for piece in split_text(document["text"]):
            chunks.append({"source": document["title"], "text": piece})
    return chunks


def make_prompt(question, found):
    # ამოცანა 2: აბრუნებს ერთ ტექსტს, სადაც ნაჭრებიც არის და კითხვაც
    context = ""
    for chunk in found:
        context += f"Source: {chunk['source']}\n{chunk['text']}\n\n"
    return f"Context:\n{context}Question: {question}"


def answer(question, chunks):
    # ამოცანა 3: აბრუნებს GPT-ის პასუხს ნაპოვნი ნაჭრების მიხედვით
    found = find_chunks(question, chunks)
    prompt = make_prompt(question, found)
    response = client.responses.create(
        model="gpt-6-luna",
        instructions=INSTRUCTIONS,
        input=prompt,
    )
    return response.output_text
