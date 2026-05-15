from random import randint
b = randint(1,100)
while True:
    a = int(input())
    if a > b:
        print('Загаданное число ментше')
    elif a < b:
        print('Загаданное число больше')
    elif  a == b:
        break
print('Вы отгадали число')