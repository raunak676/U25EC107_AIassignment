# Dictionary: keys and values {name : marks}
dict1 = {"Rohan" : 75 , "Roshan" : 89 , 
         "Pinku" : 72 , "Sohan" : 92 , "Mohan" : 94 , 
         "Reema" : 88 , "Reshma" : 84 , "Rehman" : 87 , 
         "Aryan" : 79 , "Aahan" : 67}

keys = []
values = []

for key in dict1.keys():
  keys.append(key)

for value in dict1.values():
  values.append(value)

print("Keys: ",keys)
print("Values: ",values)

#(key , value) pairs
print("\n")
for key, value in dict1.items():
  print("Key:", key, "Value:", value)