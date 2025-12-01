str = "AnumSharmaAlwaysForYou.com"
str1 = "Consulting Company"
str3 = "AnumSharma"
str4 = " great "

print(str[1]) # n
print(str[0:4]) #Anum  # if you want substring in python
print(str+str1) # concatenation

print(str3 in str) # substring check

var = str.split(".")
print(var)
print(var[0])

print(str4.strip())  # how to trim spaces 
print(str4.lstrip())
print(str4.rstrip())

