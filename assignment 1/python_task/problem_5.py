# No. of vowels
string = input("Enter a string: ")
l =[]

for i in string.lower():
  if i in "aeiou":
    l.append(i)

print("No. of vowels in string: ",len(set(l)))