import yake

def extract_yake_keywords(text, num_keywords=5):

    extractor = yake.KeywordExtractor(
        lan="en",
        n=num_keywords,
        dedupLim=0.7
    )

    keywords = extractor.extract_keywords(text)

    return keywords