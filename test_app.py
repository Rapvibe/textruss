import os
import sqlite3
from modules.readability import analyze_text

# 1. Test d'un texte vide
def test_empty_text():
    assert analyze_text("") is None
    assert analyze_text("   ") is None

# 2. Test d'un texte russe valide
def test_valid_russian_text():
    sample = "Образование играет важную роль. Оно помогает людям развиваться."
    result = analyze_text(sample)
    
    assert result is not None
    assert result["words"] == 8
    assert result["sentences"] == 2
    assert 0 <= result["score"] <= 100
    assert result["level"] in ["Лёгкий", "Средний", "Сложный"]

# 3. Test d'un texte simple vs un texte complexe
def test_difficulty_comparison():
    easy_text = "Мама мыла раму. Кот спит на полу."
    hard_text = (
        "Институционализация трансдисциплинарных методологических "
        "концепций детерминирует эпистемологическую парадигму."
    )
    
    easy_res = analyze_text(easy_text)
    hard_res = analyze_text(hard_text)
    
    assert hard_res["score"] > easy_res["score"]
