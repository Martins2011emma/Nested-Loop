
num = input("Enter a number: ")

digit_count = 0
for char in num:
    if char.isdigit():
        digit_count += 1

print("Number of digits entered:", digit_count)
