# 6
n = int(input())
f = 1
for i in range(1, n + 1):
    f *= i
print(f)

# 7
matn = input()
print(matn[::-1])

# 8
matn = input().lower()
print(sum(1 for i in matn if i in "aeiou"))

# 9
a = float(input())
amal = input()
b = float(input())
if amal == "+":
    print(a + b)
elif amal == "-":
    print(a - b)
elif amal == "*":
    print(a * b)
elif amal == "/":
    print(a / b)

# 10
soz = input()
print("Palindrom" if soz == soz[::-1] else "Palindrom emas")
