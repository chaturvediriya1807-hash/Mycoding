def my_decorator(func) :
    def wrapper() :
        print("Welcome to Python")
        func()
        print("Thankyou")
    return wrapper
@ my_decorator
def greet():
        print("Hello Student")
greet()        