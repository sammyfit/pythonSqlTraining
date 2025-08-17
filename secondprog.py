myAge = 30
myAge += 30

print(myAge)

myAge -= 10

print(myAge)

a = 50
b = 70

c = a==b
print(f'c = {a}=={b}',c)

c = a!=b
print(f'c = {a}!={b}',c)

c = a>b
print(f'c = {a}>{b}',c)

c = a<b
print(f'c = {a}<{b}',c)

x = 50
y = 50
print(f'x={x} is y={y}: ',x is y)
print(f'x={x} is not y={y}: ',x is not y)

x = 50
y = 80
print(f'x={x} is y={y}: ',x is y)
print(f'x={x} is not y={y}: ',x is not y)

x = 50
y = 80
res = x < y and y > 60
print('Result', res)

res2 = x < y or y > 100
print('Result', res2)

res3 = not(x < y)
print('Result', res3)