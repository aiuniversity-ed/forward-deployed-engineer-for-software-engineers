DOCUMENTS = [
    "Refunds are processed within 5 business days.",
    "Orders can be tracked using the order ID.",
    "Returns are accepted within 30 days.",
]

def retrieve(query: str, documents: list[str], top_k: int = 2) -> list[str]:
    stop_words = {"how", "long", "does", "the", "a", "an", "is", "my", "what"}
    terms = [
        word.strip(".,?!:;").lower()
        for word in query.split()
        if word.strip(".,?!:;").lower() not in stop_words
    ]
    if not terms:
        return []
    scored = []
    for document in documents:
        score = sum(term in document.lower() for term in terms)
        if score:
            scored.append((score, document))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [doc for _, doc in scored[:top_k]]

if __name__ == "__main__":
    question = "How long does a refund take?"
    print("Question:", question)
    results = retrieve(question, DOCUMENTS)
    print("Retrieved documents:")
    for i, doc in enumerate(results, 1):
        print(f"[S{i}] {doc}")
    if not results:
        print("No matching documents found.")
