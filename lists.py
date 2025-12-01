# list is the datatype(mutable/changeble) that allow multiple values and can be diferent datatypes
values = [1,2, "anu", 4, 5]

print(values[0]) # 1
print(values[3]) # 4
print(values[-1]) # 5
print(values[-1:])
print(values[1:4])# [2,"anu",4]

values.insert(3,"sh")

print(values) # [1, 2, 'anu', 'sh', 4, 5]

values.append("end") # add new value at end of list

print(values) # [1, 2, 'anu', 'sh', 4, 5, 'end']

# update the value
values[2] = "Kriti"

del values[0]

print(values) #[2, 'Kriti', 'sh', 4, 5, 'end']

