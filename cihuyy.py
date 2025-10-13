inputA = str(input('Masukkan Angka: '))
x = []

for i in range(0, len(inputA)):
    x.append(int(inputA[i]))

def summary(n):
    y = 0
    for i in range(0, len(n)):
        y += n[i]
    return y

print(summary(x))