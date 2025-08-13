import random

number = random.randint(1, 10)
guess = int(input("Угадай число от 1 до 10: "))

if guess == number:
    print("🎉 Угадал! Ты молодец!")
else:
    print(f"😢 Не угадал. Было число: {number}")
