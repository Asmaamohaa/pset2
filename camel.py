text = input("camelcase: ")
space = ""
for letter in text:
    if letter.isupper():
        space += "_" + letter.lower()
    else:
        space += letter
print(f"snakecase:{space}")
