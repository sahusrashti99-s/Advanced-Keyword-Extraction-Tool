def get_statistics(text):

    total_words = len(text.split())

    total_characters = len(text)

    total_sentences = len([
        sentence for sentence in text.split('.')
        if sentence.strip()
    ])

    return {
        "words": total_words,
        "characters": total_characters,
        "sentences": total_sentences
    }
