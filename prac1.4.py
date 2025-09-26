a = float(input("введіть a: "))
b = float(input("введіть b: "))
c = float(input("введіть c: "))

d = b**2 - 4*a*c

if d > 0:
    x1 = (-b + d**0.5) / (2*a)
    x2 = (-b - d**0.5) / (2*a)
    print("два корені:")
    print("x1 = {:.2f}".format(x1))
    print("x2 = {:.2f}".format(x2))
elif d == 0:
    x = -b / (2*a)
    print("один корінь:")
    print("x = {:.2f}".format(x))
else:
    print("коренів немає")