def my_decorator(func) :
    def wrapper(*args,**kwargs) :
        print("Checking...")
        func(*args,**kwargs) 
        print("Completed!")
    return wrapper

@ my_decorator
def multiply(a, b):
    print(a * b)

multiply(5, 4)        