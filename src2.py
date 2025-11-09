lowernum = int(input("Enter a number: "))
highernum = int(input("Enter a number: "))

for j in range(lowernum, highernum + 1):
    print(f"Multiplication table of {j}")
    for i in range (1,11):
        print(f"{j} x {i} = {j * i}")