import re

# Voyelles de la langue russe
VOWELS = "аеёиоуыэюя"


def clean_text(text):
    """Nettoyage du texte."""

    text = text.strip()
    text = re.sub(r"\s+", " ", text)

    return text


def extract_words(text):
    """Extraction des mots russes."""

    words = re.findall(
        r"[а-яёА-ЯЁ]+",
        text.lower()
    )

    return words


def extract_sentences(text):
    """Extraction des phrases."""

    sentences = re.split(
        r"[.!?]+",
        text
    )

    return [
        sentence.strip()
        for sentence in sentences
        if extract_words(sentence)
    ]


def count_syllables(word):
    """Comptage approximatif des syllabes."""

    return sum(
        1 for letter in word.lower()
        if letter in VOWELS
    )


def get_text_statistics(text):
    """Calcul des statistiques générales."""

    words = extract_words(text)
    sentences = extract_sentences(text)

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "character_count": len(text),
        "syllable_count": sum(
            count_syllables(word)
            for word in words
        )
    }
