print("Half Pyramid of Star(*)")
n=int(input("Enter the number of row"))
for i in range(n):
    for a in range(i+1):
        print("* ", end="")
    print()