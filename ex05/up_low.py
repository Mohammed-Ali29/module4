
x = input("Give me any word")

result= []

for char in x :

 if char.isupper():
  result.append(char.lower())
 elif char.islower():
  result.append(char.upper())
 else:
  result.append(char)

final = "".join(result)

print(final)
