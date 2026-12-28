def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function Started")

        func(*args, **kwargs)

        print("Function Ended")

    return wrapper


@my_decorator
def add(a, b):
    print(a + b)


add(10, 20)