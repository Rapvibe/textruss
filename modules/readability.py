from modules.text_processor import (
    extract_words,
    extract_sentences,
    count_syllables
)


def normalize(value, minimum, maximum):
    """Нормализация показателя от 0 до 1."""

    if maximum <= minimum:
        raise ValueError("Некорректный диапазон")

    result = (value - minimum) / (maximum - minimum)

    return max(0.0, min(1.0, result))


def analyze_text(text):
    """Автоматическая оценка сложности текста."""

    words = extract_words(text)
    sentences = extract_sentences(text)

    if not words:
        return None

    word_count = len(words)
    sentence_count = len(sentences)

    avg_sentence = word_count / sentence_count

    avg_word = sum(
        len(word) for word in words
    ) / word_count

    long_words = sum(
        1 for word in words if len(word) >= 10
    )

    long_ratio = long_words / word_count

    avg_syllables = sum(
        count_syllables(word) for word in words
    ) / word_count

    x1 = normalize(avg_sentence, 5, 30)
    x2 = normalize(avg_word, 3, 12)
    x3 = normalize(long_ratio, 0, 0.5)
    x4 = normalize(avg_syllables, 1, 5)

    score = 100 * (
        0.35 * x1 +
        0.25 * x2 +
        0.25 * x3 +
        0.15 * x4
    )

    score = round(score, 2)

    if score <= 33:
        level = "Лёгкий"

    elif score <= 66:
        level = "Средний"

    else:
        level = "Сложный"

    return {
        "words": word_count,
        "sentences": sentence_count,
        "avg_sentence": round(avg_sentence, 2),
        "avg_word": round(avg_word, 2),
        "long_ratio": round(long_ratio * 100, 2),
        "avg_syllables": round(avg_syllables, 2),
        "score": score,
        "level": level
    }
