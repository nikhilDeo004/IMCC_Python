def announce(func):
    def wrapper(*args):
        print(f"Calling {func.__name__}")
        return func(*args)
    return wrapper

@announce
def add(a,b):
    return a+b

print(add(2,3))