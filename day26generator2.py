def my_generator() :
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

y = my_generator()

for value in y :
    if value%2 != 0 :
      print(value)