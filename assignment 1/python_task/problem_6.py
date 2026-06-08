# Second largest no.
n = int(input("Enter no. of elements in the list: "))
list1 = []

for i in range (0, n):
    entry = int(input(f"Enter element {i} : "))
    list1.append(entry)

list1.remove(max(list1))
print(f"Second largest no. in list: {max(list1)}")