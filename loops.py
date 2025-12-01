greeting = "Good Morning"

if greeting == "Good Morning":
    print("condition matches")
    print("second line")
else:
    print("condition do not match")
print("if else condition code is completed")

# for loop : for how many range we have to iterate

obj= [2,3,4,5,6]

for i in obj:
    print(i)

# sum of first natural numbers 1+2+3+4+5 = 15
sum=0
for j in range(1,6): # iterate 1,2,3,4,5
    sum = sum + j
print(sum)

print("************")
for k in range(1,10,2): # will print 1 3 5 7 9
    print(k)

print("************")

for m in range(10): # will print 0 to 9
    print(m)