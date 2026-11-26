def show_info(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")

show_info(name="Asha",age=20)

student = {"name":"Ravi","city":"Pune"}
show_info(**student)

