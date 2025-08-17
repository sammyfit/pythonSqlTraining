print("Hello!")

emp_name='Samrat'
print(emp_name)

emp_code="554"

eCode = int(emp_code)
print(type(eCode))

eList = list(emp_name)
print(eList)
print(type(eList))

print(id(emp_code)) #-> Memory address where emp_code is stored
print(id(eCode))

print(id(eList))
print(eList[0])

print(id(eList[0]))

name=input('Enter your name:')
print(name)

num1 = int(input("Enter num 1: "))
num2 = int(input("Enter num 2: "))

print(f'Addition of {num1} and {num2} is',num1+num2)