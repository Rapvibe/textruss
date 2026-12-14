import streamlit as st
import pandas as pd

from modules.readability import analyze_text
from modules.database import (
    init_database,
    save_analysis,
    get_history,
    clear_history
)


# ==========================================
# CONFIGURATION DE L'APPLICATION
# ==========================================

st.set_page_config(
    page_title="TextRuss",
    page_icon="📚",
    layout="wide"
)

init_database()


# ==========================================
# STYLE DE L'APPLICATION
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: bold;
    color: #2563EB;
}

.subtitle {
    font-size: 18px;
    color: #64748b;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MENU DE NAVIGATION
# ==========================================

st.sidebar.title("📚 TextRuss")

st.sidebar.write("Система анализа текста")

page = st.sidebar.radio(
    "Главное меню",
    [
        "Главная",
        "Анализ текста",
        "История анализов",
        "Статистика",
        "О программе"
    ]
)


# ==========================================
# PAGE 1 : ACCUEIL
# ==========================================

if page == "Главная":

    st.markdown(
        '<p class="main-title">TextRuss</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Автоматическая оценка '
        'сложности и удобочитаемости русского текста</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.header("Добро пожаловать!")

    st.write("""
    TextRuss — программная система,
    предназначенная для автоматического анализа
    русскоязычных текстов.

    Система вычисляет лингвистические показатели
    и определяет предварительный уровень сложности
    текста на основе математической модели.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.info("📖 Автоматический анализ текста")

    with col2:
        st.success("📊 Расчёт индекса сложности")

    st.subheader("Основные возможности")

    st.write("""
    - Анализ слов и предложений.
    - Расчёт средней длины слов.
    - Определение доли длинных слов.
    - Подсчёт слогов.
    - Вычисление индекса сложности.
    - Сохранение результатов в базе данных.
    """)


# ==========================================
# PAGE 2 : ANALYSE
# ==========================================

elif page == "Анализ текста":

    st.header("🔍 Анализ русского текста")

    text = st.text_area(
        "Введите текст для анализа:",
        height=250,
        placeholder="Введите русский текст здесь..."
    )

    if st.button(
        "Анализировать текст",
        use_container_width=True
    ):

        result = analyze_text(text)

        if result is None:

            st.error(
                "Пожалуйста, введите текст для анализа."
            )

        else:

            save_analysis(text, result)

            st.success("Анализ успешно завершён!")

            st.subheader("Результаты анализа")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Количество слов",
                result["words"]
            )

            col2.metric(
                "Количество предложений",
                result["sentences"]
            )

            col3.metric(
                "Индекс сложности",
                result["score"]
            )

            st.subheader("Уровень сложности")

            st.progress(
                result["score"] / 100
            )

            if result["level"] == "Лёгкий":

                st.success("Уровень: Лёгкий")

            elif result["level"] == "Средний":

                st.warning("Уровень: Средний")

            else:

                st.error("Уровень: Сложный")

            st.subheader("Лингвистические показатели")

            metrics = {
                "Показатель": [
                    "Средняя длина предложения",
                    "Средняя длина слова",
                    "Доля длинных слов (%)",
                    "Среднее количество слогов"
                ],

                "Значение": [
                    result["avg_sentence"],
                    result["avg_word"],
                    result["long_ratio"],
                    result["avg_syllables"]
                ]
            }

            st.dataframe(
                pd.DataFrame(metrics),
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Оценка является экспериментальной "
                "и основана на выбранной математической модели."
            )


# ==========================================
# PAGE 3 : HISTORIQUE
# ==========================================

elif page == "История анализов":

    st.header("📋 История анализов")

    history = get_history()

    if history:

        df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "Текст",
                "Количество слов",
                "Количество предложений",
                "Индекс сложности",
                "Уровень",
                "Дата анализа"
            ]
        )

        st.dataframe(
            df.drop(columns=["Текст"]),
            use_container_width=True,
            hide_index=True
        )

        with st.expander("Просмотреть тексты"):

            for row in history:

                st.write(f"**Анализ № {row[0]}**")
                st.write(row[1])
                st.divider()

        csv = df.to_csv(
            index=False
        ).encode("utf-8-sig")
        st.download_button(
            "📥 Скачать результаты CSV",
            data=csv,
            file_name="textruss_history.csv",
            mime="text/csv"
        )

        if st.button("🗑️ Очистить историю", type="primary"):
            clear_history()
            st.rerun()

    else:


        st.info("История анализов пока пуста.")


# ==========================================
# PAGE 4 : STATISTIQUES
# ==========================================

elif page == "Статистика":

    st.header("📊 Статистика анализов")

    history = get_history()

    if history:

        df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "Текст",
                "Слова",
                "Предложения",
                "Индекс",
                "Уровень",
                "Дата"
            ]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Всего анализов",
            len(df)
        )

        col2.metric(
            "Средний индекс",
            round(df["Индекс"].mean(), 2)
        )

        col3.metric(
            "Среднее количество слов",
            round(df["Слова"].mean(), 2)
        )

        st.subheader("Сравнение индексов сложности")

        chart_data = df[["ID", "Индекс"]].set_index("ID")

        st.bar_chart(chart_data)

        st.subheader("Распределение уровней сложности")

        distribution = (
            df["Уровень"]
            .value_counts()
        )

        st.bar_chart(distribution)

    else:

        st.info(
            "Для отображения статистики "
            "необходимо выполнить анализ текста."
        )


# ==========================================
# PAGE 5 : A PROPOS
# ==========================================

elif page == "О программе":

    st.header("О программе")

    st.write("""
    TextRuss — программная система
    автоматической оценки сложности
    и удобочитаемости русского текста.
    """)

    st.subheader("Технические характеристики")

    st.write("""
    Язык программирования: Python

    Веб-фреймворк: Streamlit

    База данных: SQLite

    Обработка текста: регулярные выражения

    Метод оценки: математическая модель
    """)
    
    st.subheader("Назначение системы")

    st.write("""
    Система предназначена для анализа
    лингвистических характеристик текста,
    вычисления индекса сложности
    и определения предварительного уровня
    удобочитаемости.
    """)

    st.caption("TextRuss — версия 1.0")
