
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Checking..")

        result = func(*args, **kwargs)

        print("Completed")

        return result + 5

    return wrapper


@my_decorator
def calculate():
    return 10


answer = calculate()
print(answer)
