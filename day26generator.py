def even_numbers() :

   yield 4
   yield 6
   yield 8
   yield 10

y = even_numbers()

for value in y:
    print(value)