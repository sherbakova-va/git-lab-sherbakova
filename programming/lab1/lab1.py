import math
x1 = 1
x2 = 3
h = float(input())


x = x1
z = int((x2 - x1) / h + 0.00001)
for i in range(z + 1):
  x = x1 + i * h
  y = 3 * math.sin(math.sqrt(x)) + 0.25 * x - 3
  print("x =", round(x, 4), "y =", round(y, 4))
  


x = x1
while x <= x2 + 0.00001:
  y = 3 * math.sin(math.sqrt(x)) + 0.25 * x - 3
  print("x =", round(x, 4), "y =", round(y, 4))
  x += h
