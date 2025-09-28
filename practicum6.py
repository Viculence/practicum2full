height = float(input('Введите рост в дюймах: '))
weight = float(input('Введите вес в фунтах: '))

IMT = (weight / (height ** 2)) * 703
a = round (IMT, 2)

print('ИМТ составляет:', a)