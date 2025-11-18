# 4-gallon jug = x
# 3-gallon jug = y

x = 0
y = 0
print("Initial: x =", x, ", y =", y)
y = 3
print("Step 1: Fill 3-gallon jug → x =", x, ", y =", y)
x = y
y = 0
print("Step 2: Pour 3-gallon into 4-gallon → x =", x, ", y =", y)
y = 3
print("Step 3: Fill 3-gallon jug → x =", x, ", y =", y)
need = 4 - x
x = 4
y -= need
print("Step 4: Pour till 4-gallon is full → x =", x, ", y =", y)
x = 0
print("Step 5: Empty 4-gallon jug → x =", x, ", y =", y)
x = y
y = 0
print("Step 6: Pour remaining water into 4-gallon → x =", x, ", y =", y)

print("Final: x =", x, ", y =", y)
