s1 = 0.0
for n in range(1, 11):
    for m in range(1, 19):
        v = (m * n + 1.0) / (0.2 * (m * m + n * n))
        s1 += v ** (1.0 / 5.0)

s2 = 0.0
n = 1
while n <= 10:
    m = 1
    while m <= 18:
        v = (m * n + 1.0) / (0.2 * (m * m + n * n))
        s2 += v ** (1.0 / 5.0)
        m += 1
    n += 1

s3 = 0.0
n = 1
while n <= 10:
    for m in range(1, 19):
        v = (m * n + 1.0) / (0.2 * (m * m + n * n))
        s3 += v ** (1.0 / 5.0)
    n += 1

print(s1)
print(s2)
print(s3)
