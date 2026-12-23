import base64
import hashlib

# Эксперимент А: Base64
s = "Учебный проект"
enc = base64.b64encode(s.encode("utf-8")).decode("utf-8")
dec = base64.b64decode(enc).decode("utf-8")
print("Исходная строка:", s)
print("Base64:", enc)
print("Восстановлено:", dec)

# Эксперимент Б: SHA-256
with open("practice6/example.txt", "w", encoding="utf-8") as f:
    f.write("Учебный текст для проверки целостности")

h1 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()
print("SHA-256 до изменения:", h1)

with open("practice6/example.txt", "a", encoding="utf-8") as f:
    f.write("!")

h2 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()
print("SHA-256 после изменения:", h2)
print("Хеш изменился:", h1 != h2)
