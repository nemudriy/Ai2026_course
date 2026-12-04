
import tkinter as tk
from tkinter import messagebox
from transformers import pipeline

# Загружаем готовую обученную модель
print("Загружаем нейросеть...")
model = pipeline(
    "text-classification",
    model="cointegrated/rubert-tiny-sentiment-balanced"
)
print("Нейросеть готова!")

# Анализируем текст
def analyze():
    text = entry.get().strip()

    if not text:
        messagebox.showwarning("Ошибка", "Напиши что-нибудь!")
        return

    result = model(text)[0]

    label = result["label"]
    confidence = result["score"] * 100

    # Переводим ответ модели на русский
    moods = {
        "positive": "ПОЗИТИВ",
        "neutral": "НЕЙТРАЛЬНО",
        "negative": "НЕГАТИВ"
    }

    comments = {
        "positive": "Позитивный",
        "neutral": "Нейтральный",
        "negative": "Негативный"
    }

    result_label.config(
        text=f"Настроение: {moods[label]}\n"
             f"Уверенность модели: {confidence:.1f}%\n\n"
             f"{comments[label]}"
    )

# Создаём окно
window = tk.Tk()
window.title("Анализатор настроения сообщений")
window.geometry("450x350")
window.resizable(False, False)

title = tk.Label(
    window,
    text="Анализатор текста",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

entry = tk.Entry(window, font=("Arial", 12), width=40)
entry.pack(pady=10)

entry.insert(0, "Сегодня прекрасный день!")

button = tk.Button(
    window,
    text="АНАЛИЗИРОВАТЬ",
    font=("Arial", 12, "bold"),
    command=analyze
)
button.pack(pady=15)

result_label = tk.Label(
    window,
    text="Здесь появится вердикт ИИ",
    font=("Arial", 12),
    justify="center"
)
result_label.pack(pady=20)

window.mainloop()
