# Remove duplicates from list 
n = int(input("Enter no. of elements in the list: "))
list1 = []

for i in range (0, n):
    entry = int(input(f"Enter element {i} : "))
    list1.append(entry)

new_list = []
for entry in list1:
    if entry not in new_list:
        new_list.append(entry)

print(f"New list: {new_list}")