def total(*args):
    return sum(args)

def average(*args):
    return sum(args)/len(args) if args else 0

print(total(1,2,3))
print(average(1,2,3))