import random

words = ["питон", "алхимия", "программа", "терминал", "игра"]
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = set()

print("🎯 Игра: Виселица. Угадай слово!")

while attempts > 0 and "_" in guessed:
    print("Слово: ", " ".join(guessed))
    print(f"Осталось попыток: {attempts}")
    letter = input("Введи букву: ").lower()

    if not letter or len(letter) != 1 or not letter.isalpha():
        print("⚠️ Введи одну букву.")
        continue

    if letter in used_letters:
        print("⛔ Ты уже пробовал эту букву.")
        continue

    used_letters.add(letter)

    if letter in word:
        for i, l in enumerate(word):
            if l == letter:
                guessed[i] = letter
        print("✅ Верно!")
    else:
        attempts -= 1
        print("❌ Нет такой буквы.")

if "_" not in guessed:
    print("🎉 Ты победил! Слово было:", word)
else:
    print("💀 Ты проиграл. Слово было:", word)
