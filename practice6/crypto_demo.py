import base64, hashlib

s = "Учебный проект"
enc = base64.b64encode(s.encode()).decode()
dec = base64.b64decode(enc).decode()
print("Исходная:", s)
print("Base64:", enc)
print("Восстановлено:", dec)

with open("practice6/example.txt", "w", encoding="utf-8") as f:
    f.write("Учебный текст для проверки целостности")

h1 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()
print("SHA-256 до:", h1)

with open("practice6/example.txt", "a", encoding="utf-8") as f:
    f.write("!")

h2 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()
print("SHA-256 после:", h2)
print("Изменился:", h1 != h2)
