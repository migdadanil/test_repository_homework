# Работа №1
import re

a = 5
b = 4.89
print(a+b , a-b , a*b , a/b)

r = 5
s = r**2 * 3.14159
print(s, round(s, 2))

print("Новая работа")

# Работа №2
text  = " Hello, Python! "
texy_now = text.strip().replace("!", "?").upper()
print(texy_now)
texy_now = texy_now.replace("?","!").lower()
if texy_now == "hello, python!":
    print("все хорошо")

print("Новая работа")

# Работа №3
numbers = [7,2,5]
numbers.append(4)
numbers.insert(1,10)
numbers_dop = [1,1,1]
numbers.extend(numbers_dop)
numbers.remove(7)
pop = numbers[:-1]
pop.sort()
pop.sort(reverse=True)
print(pop.count(2))
print(pop.index(1))
copy = pop.copy()
deeplcopy = pop.copy()
pop.clear()
print(copy,deeplcopy,pop)

print("Новая работа")

# Работа №4
t = (1, 2, 3)
try:
    t[1]==100
except :
    print("1234")
t1 = (4,5)
t2 = t + t1
print(t2)
print(t2.count(3))
print(t2.index(4))
print(t)

print("Новая работа")

# Работа №5
values = [3,1,3,2,1,5,2]
unique_values = set(values)
print(unique_values, len(set(unique_values)))
other = {2, 4, 5}
print(unique_values & other, "- пересечение")
print(unique_values | other, "- объединение")
print(unique_values - other, other - unique_values)

print("Новая работа")

# Работа №6
scores = {"Alice":85, "Bob":90}
scores["Charlie"] = 78
scores["Bob"] = 95
print(scores.get("Dave", None))
scores.pop("Alice")
print(scores)
assert "Alice" not in scores
print(scores.keys())
print(scores.values())

print("Новая работа")

# Работа №7
text = """
    Python is a powerful programming language. 
    It is used in data science, web development, automation, and many other fields!
    PYTHON is easy to learn, yet very versatile.
"""
text = text.strip().lower().replace("!",".")
predl = text.split(".")
predl_now = [x.strip() for x in predl]
print(predl_now[:-1])
predl1 = predl_now[0]
text1 = predl1.split(" ")
print("text1 =", text1)
print(text1.count("python"))
if text1[0] == "python" and text1[-1] == "language" :
    print("yes")
else:
    print("no")
count_a = list(predl1).count("a")
print(len(text1), count_a, predl_now[0].find("data"))
text1 = "-".join(text1)
print(text1)
text1 = predl1.split(" ")
print(text1)
word_counts = {}
for y in text1:
    word_counts[y] = word_counts.get(y, 0) + 1
print(word_counts)


# Функция
def clean_text(text):
    text = text.lower().strip()
    return text