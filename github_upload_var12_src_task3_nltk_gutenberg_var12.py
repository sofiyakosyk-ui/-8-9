import re
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize

TEXT_NAME = "edgeworth-parents.txt"


def main() -> None:
    raw_text = gutenberg.raw(TEXT_NAME)
    tokens = [t.lower() for t in word_tokenize(raw_text) if re.search(r"[A-Za-z]", t)]

    print("Усього слів:", len(tokens))
    print("Унікальних слів:", len(set(tokens)))

    freq_raw = nltk.FreqDist(tokens).most_common(10)
    print("Топ-10 (до очищення):", freq_raw)

    stop_words = set(stopwords.words("english"))
    clean_tokens = [w for w in tokens if w.isalpha() and w not in stop_words]
    freq_clean = nltk.FreqDist(clean_tokens).most_common(10)
    print("Топ-10 (без стоп-слів і пунктуації):", freq_clean)

    stemmer = PorterStemmer()
    lemmatizer = WordNetLemmatizer()
    print("Топ-10 (стемінг):", nltk.FreqDist(stemmer.stem(w) for w in clean_tokens).most_common(10))
    print("Топ-10 (лематизація):", nltk.FreqDist(lemmatizer.lemmatize(w) for w in clean_tokens).most_common(10))

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.3))
    axes[0].barh([w for w, _ in freq_raw][::-1], [c for _, c in freq_raw][::-1])
    axes[0].set_title("Топ-10 слів (до очищення)")
    axes[1].barh([w for w, _ in freq_clean][::-1], [c for _, c in freq_clean][::-1])
    axes[1].set_title("Топ-10 слів (без стоп-слів і пунктуації)")
    plt.tight_layout()
    plt.savefig("pr9_top10_var12.png", dpi=150)


if __name__ == "__main__":
    main()
