#variable=value
a=10
print(a)

# Multiple variable assignment
a, b, c = 1, 2, 3
print(a, b, c)

# Assigning multiple values to a single variable (Tuple)
c = 9, 8, 7
print(c)
print(type(c))

# Rules for naming variables:
#1. Variable names can contain letters (A-Z, a-z).
#2. Variable names can contain numbers, but cannot start with numbers.
#3. Underscores (_) are allowed.
#4. Variable names are case-sensitive.
#5. Python keywords cannot be used as variable names.

#Legal variable names:

myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"

print(myvar)
print(my_var)
print(_my_var)
print(myVar)
print(MYVAR)
print(myvar2)

#Multi Words Variable Names:

#1.Camel Case:
myVariableName = "John"

#2.Pascal Case:
MyVariableName = "John"

#3.Snake Case:
my_variable_name = "John"

print(myVariableName)
print(MyVariableName)
print(my_variable_name)