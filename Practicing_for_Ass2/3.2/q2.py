def evens(n):
    for i in range(0,n+1,2):
        yield i

print(list(evens(5)))