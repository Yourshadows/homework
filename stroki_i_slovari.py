# 1. Очистка и регистр
text = "  Привет, Python!  ".strip()
print(text)
print(text.upper())
print(text.lower())

print()  # разделитель между заданиями

# 2. Индексы и срезы
word = "программа"
print(word[0])
print(word[-1])
print(word[:3])
print(word[::-1])

print()

# 3. Разбиение и сборка
text = "Иванов Иван Иванович"
parts = text.split()
for part in parts:
    print(part)
print(" | ".join(parts))

print()

# 4. Каталог товаров
prices = {"яблоко": 80, "груша": 120}
prices["слива"] = 150
prices["яблоко"] = 90
del prices["груша"]
print(prices)
print(len(prices))

print()

# 5. Профиль студента
student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)

print()

# 6. Успешные результаты
scores = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in scores.items():
    if score >= 60:
        print(f"{name} — {score}")

print()

# 7. Частота слов
text = "москва казань москва"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
for word, count in counts.items():
    print(word, count)
