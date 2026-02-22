def comparison_agent(documentations):
    common_terms = set()

    for doc in documentations:
        words = set(doc.lower().split())
        if not common_terms:
            common_terms = words
        else:
            common_terms &= words

    return [w for w in common_terms if len(w) > 6]
