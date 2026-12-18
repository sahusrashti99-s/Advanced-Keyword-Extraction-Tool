from sklearn.feature_extraction.text import TfidfVectorizer

def extract_keywords(text, num_keywords=5):

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=100
    )

    matrix = vectorizer.fit_transform([text])

    words = vectorizer.get_feature_names_out()
    scores = matrix.toarray()[0]

    results = sorted(
        zip(words, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return results[:num_keywords]
