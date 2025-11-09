name = str(input("Enter a character: "))
name = name.lower()
countedCharacter = []
for x in name:
    count = 0
    if x not in countedCharacter:
        for y in name:
            if x == y:
                count += 1
                print(f"{x} count is: {count}")
                countedCharacter.append(x)