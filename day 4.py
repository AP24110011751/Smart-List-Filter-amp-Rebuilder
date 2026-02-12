n = int(input("Enter the length data list: "))
data = []

for i in range(n):
    x = input("Enter Data into the list: ")
    data.append(x)

numbers = []
strings = []
Numcount = 0
Strcount = 0

for item in data:
    is_num = True

    if item == "":
        is_num = False
    else:
        for ch in item:
            if ch < "0" or ch > "9":
                is_num = False
                break

    if is_num:
        numbers.append(int(item))
        Numcount = Numcount + 1
    else:
        if item != "":
            strings.append(item)
            Strcount = Strcount + 1

print("Numbers List:", numbers)
print("Strings List:", strings)
print("Total Numbers:", Numcount)
print("Total Strings:", Strcount)
