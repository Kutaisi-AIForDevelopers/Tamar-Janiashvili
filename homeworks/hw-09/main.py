from embeddings import cosine_similarity, get_embeddings
from search import semantic_search


def task_1():
    print("\n--- ამოცანა 1 ---")
    texts = [
        "headphones",
        "Large wireless headphones with strong noise cancelling. Great for travel.",
    ]
    for text, vector in zip(texts, get_embeddings(texts)):
        print("ტექსტი:", text)
        print("ვექტორის სიგრძე:", len(vector))
        print("პირველი 5 რიცხვი:", vector[:5])


def task_2():
    print("\n--- ამოცანა 2 ---")
    print("შემოწმება (0.996):", round(cosine_similarity([9, 2], [8, 1]), 3))
    print("შემოწმება (0.424):", round(cosine_similarity([9, 2], [2, 9]), 3))

    first = "cheap laptop"
    others = [
        "budget notebook computer",
        "wireless headphones",
        "it will rain tomorrow",
    ]
    vectors = get_embeddings([first] + others)
    for text, vector in zip(others, vectors[1:]):
        score = cosine_similarity(vectors[0], vector)
        print(f"{score:.3f}  {first} | {text}")


def task_3():
    print("\n--- ამოცანა 3 ---")
    while True:
        query = input("რას ეძებ? (ინგლისურად) ").strip()
        if query.lower() == "exit":
            break
        if not query:
            continue
        for product in semantic_search(query):
            print(f"  {product['score']:.3f}  {product['name']} ({product['price']} ლარი)")


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()
