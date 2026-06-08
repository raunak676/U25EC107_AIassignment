# Print odd and even no.
n = int(input("Enter no. of elements in the list: "))
l = []

for i in range (0, n):
    entry = int(input(f"Enter element {i} : "))
    l.append(entry)

even = []
odd = []

for i in l:
    if (i%2) == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even numbers: ", even)
print("Odd numbers: ", odd)