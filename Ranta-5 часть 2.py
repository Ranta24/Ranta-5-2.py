>>> a = float(input("Введите первое число: "))
Введите первое число: 5
>>> b = float(input("Введите второе число: "))
Введите второе число: 3
>>> if a > b:
... print(f"Большее число 5, меньшее число 3")
  File "<stdin>", line 2
    print(f"Большее число 5, меньшее число 3")
    ^
IndentationError: expected an indented block after 'if' statement on line 1
>>> print(f"Большее число: 5, меньшее число: 3")     
Большее число: 5, меньшее число: 3
>>> print(f"Большее число: 3, меньшее число: 5")     
Большее число: 3, меньшее число: 5
>>> import math
>>> x = float(input("Введите значение x: "))
Введите значение x: 6
>>> y = math.sin(0.0109**2)
>>> 3 * 0,00011881
  File "<stdin>", line 1
    3 * 0,00011881
          ^^^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> print(f"Значение y: 0,4") 
Значение y: 0,4
>>> import math
>>> x = float(input("Введите значение x: "))
Введите значение x: 3
>>> y = math.sin(6)**2 
>>> y = math.sin(3)**2 
>>> y = -1 * 0,03
  File "<stdin>", line 1
    y = -1 * 0,03
               ^
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
>>> print(f"Значение y: -0,03") 
Значение y: -0,03
>>> x = float(input("Введите координату x: "))
Введите координату x: 4
>>> y = float(input("Введите координату y: "))
Введите координату y: 5
>>> print("Точка попадает в область I - 5") 
Точка попадает в область I - 5
>>> x = float(input("Введите координату x: "))
Введите координату x: 3
>>> y = float(input("Введите координату y: "))
Введите координату y: 6
>>> print("Точка попадает в область II - 6") 
Точка попадает в область II - 6
>>>
 *  Журнал восстановлен 

PS C:\Users\Home> python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> x = float(input("Введите x для графика (a): "))
Введите x для графика (a): 1
>>> def y_a(x):
... if 1 <= 2:
  File "<stdin>", line 2
    if 1 <= 2:
    ^
IndentationError: expected an indented block after function definition on line 1
>>> return 1
  File "<stdin>", line 1
SyntaxError: 'return' outside function
>>> print("y = 1")
y = 1
>>> x = float(input("Введите x для графика (б): "))
Введите x для графика (б): 2
>>> def y_a(2):
  File "<stdin>", line 1
    def y_a(2):
            ^
SyntaxError: invalid syntax
>>> if 2 <= 3
  File "<stdin>", line 1
    if 2 <= 3
             ^
SyntaxError: expected ':'
>>> print("y = 2")
y = 2
>>> import math
>>> x = float(input("Введите x: "))
Введите x: 5
>>> math.sin(5) < 0:
  File "<stdin>", line 1
    math.sin(5) < 0:
                   ^
SyntaxError: invalid syntax
>>> k = 5 ** 2
>>> k = abs(5) 
>>> print("f(x) = 5")
f(x) = 5
>>> a = float(input("Введите первое число: "))
Введите первое число: 3
>>> b = float(input("Введите второе число: "))
Введите второе число: 7
>>> max_val = 3 if 3 > 7 else 7 
>>> min_val = 3 if 3 < 7 else 7 
>>> print("Максимальное значение: 7")
Максимальное значение: 7
>>> print("Минимальное значение: 3")
Минимальное значение: 3
>>> km = float(input("Введите расстояние в километрах: "))
Введите расстояние в километрах: 55
>>> feet = float(input("Введите расстояние в футах: "))
Введите расстояние в футах: 30
>>> feet_in_km = 30 * 0.3048 / 1000   
>>> if km < feet_in_km:                     
...                                         
  File "<stdin>", line 2

    ^
IndentationError: expected an indented block after 'if' statement on line 1
>>> if 55 < 0,0091:   
  File "<stdin>", line 1
    if 55 < 0,0091:
             ^
SyntaxError: invalid syntax
>>> if 55 < 0,0091:
  File "<stdin>", line 1
    if 55 < 0,0091:
             ^
SyntaxError: invalid syntax
>>> print("Первое условие "Расстояние в километрах меньше" - не выполняется")
  File "<stdin>", line 1
    print("Первое условие "Расстояние в километрах меньше" - не выполняется")
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print("Расстояние в километрах меньше не выполняется.")                  
Расстояние в километрах меньше не выполняется.
>>> print("Расстояние в футах меньше выполняется.") 
Расстояние в футах меньше выполняется.
>>>  print("Расстояния равны и так является истиной.") 
  File "<stdin>", line 1
    print("Расстояния равны и так является истиной.")
IndentationError: unexpected indent
>>>  print("Расстояния равны не выполняется.")
  File "<stdin>", line 1
    print("Расстояния равны не выполняется.")
IndentationError: unexpected indent
>>>  print("Расстояния равны не выполняется.") 
  File "<stdin>", line 1
    print("Расстояния равны не выполняется.")
IndentationError: unexpected indent
>>> speed_kmh = float(input("Введите скорость в км/ч: "))
Введите скорость в км/ч: 60
>>> speed_ms = float(input("Введите скорость в м/с: "))
Введите скорость в м/с: 50
>>> speed_kmh_ms = 60 * 1000 / 3600
>>> print("Скорость в км/ч больше нет.") 
Скорость в км/ч больше нет.
>>> print("Скорость в м/с больше да.") 
Скорость в м/с больше да.
>>> print("Скорости равны нет.") 
Скорости равны нет.
>>> import math
>>> radius = float(input("Введите радиус круга: "))
Введите радиус круга: 14
>>> side = float(input("Введите сторону квадрата: "))
Введите сторону квадрата: 15
>>> area_circle = math.pi * (14 ** 2)
>>> area_square = 15 ** 2
>>> print("Площадь круга больше да.")        
Площадь круга больше да.
>>> print("Площадь квадрата больше нет.") 
Площадь квадрата больше нет.
>>> print("Площади равны нет.") 
Площади равны нет.
>>> mass1 = float(input("Масса 1-го тела: ")),          
Масса 1-го тела: 80
>>> volume1 = float(input("Объём 1-го тела: "))                                    
Объём 1-го тела: 100
>>> mass2 = float(input("Масса 2-го тела: "))          
Масса 2-го тела: 70
>>> volume2 = float(input("Объём 2-го тела: "))                                    
Объём 2-го тела: 120
>>> denisty = 80 / 100
>>> denisty2 = 70 / 120
>>> print("Плотность 1-го тела больше да.") 
Плотность 1-го тела больше да.
>>> print("Плотность 2-го тела больше нет.") 
Плотность 2-го тела больше нет.
>>> print("Плотности равны нет.") 
Плотности равны нет.
>>> a = float(input("Коэффициент a: "))
Коэффициент a: 1
>>> b = float(input("Коэффициент b: "))
Коэффициент b: 10
>>> c = float(input("Коэффициент c: "))
Коэффициент c: 9
>>> D = 100 - 64
>>> print("Уравнение имеет корни да.") 
Уравнение имеет корни да.
>>> U1 = float(input("Напряжение 1-го участка: "))     
Напряжение 1-го участка: 7
>>> R1 = float(input("Сопротивление 1-го участка: "))                                            
Сопротивление 1-го участка: 5
>>> U2 = float(input("Напряжение 2-го участка: "))     
Напряжение 2-го участка: 9
>>> R2 = float(input("Сопротивление 2-го участка: "))                                         
Сопротивление 2-го участка: 4
>>> I1 = 7 / 5
>>> I2 = 9 / 4
>>> print("Меньший ток протекает по 1-му участку да.") 
Меньший ток протекает по 1-му участку да.
>>> m = int(input("Введите число m: "))
Введите число m: 8
>>> n = int(input("Введите число n: "))
Введите число n: 4
>>> print(f"Частное от деления: {m // n} да") 
Частное от деления: 2 да
>>> a = int(input("Введите делитель a: "))
Введите делитель a: 20
>>> 
>>> n = int(input("Введите число n: "))
Введите число n: 10
>>> print(f"{20} является делителем {10}.")
20 является делителем 10.