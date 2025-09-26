a = int(input ('введіть чмсло: (a):'))
b = int(input ('введіть чмсло: (b):'))

import math

print("1. сума:", a + b)
print("2. різниця:", a - b)
print("3. добуток:", a * b)
print("4. середнє арифметичне:", (a + b) / 2)
print("5. середнє геометричне:", math.sqrt(a * b))
print("6. відстань (|a - b|):", abs(a - b))
print("7. максимум:", max(a, b))
print("8. мінімум:", min(a, b))
print("9. сума квадратів:", a**2 + b**2)
print("10. квадрат суми:", (a + b)**2)
print("11. a в степені b:", a ** b)
