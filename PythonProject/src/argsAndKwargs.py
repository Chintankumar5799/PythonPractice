def my_func(*args):
    for arg in args:
        print(arg)
my_func(1,2,3,4,5)


# sum using args
def add_num(*args):
    return sum(args)

print(add_num(3,4,5))


# multiply
def multiply_num(*args):
    result=1
    for arg in args:
        result *= arg
    return result
print(multiply_num(3,4,5))


# access argument by index
def first_two(*args):
    if len(args)>=2:
        print (f"First: {args[0]} and Two: {args[1]}")
    else:
        print ("less than two")
first_two("sdvv","dsvsd","r8wtwegn")


# ----------- Kwargs ----------

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
print_kwargs(name="CHintan", age=26)


# list of dictionary using kwargs

people=({"name":"Abhishek","age":26},{"name":"Harsh","age":30,"phone":7228862187})

def show_person(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

for person in people:
    show_person(**person)


# number as a key is not possible
# def number_key(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
#
# number_key({"a"=1, "b"=2})


# ---------- Combination of things --------------
def show_combine(*args,**kwargs):
    print("Print args",*args)
    print(f"Print kwargs {kwargs}")


show_combine(1,2,3,firstName="Tom",lastName="Smith")

# for loop for args and kwargs
def log_events(*args,**kwargs):
    for event in args:
        print(event)
    for key,value in kwargs.items():
        print(f"{key}: {value}")

log_events("Joe","Smith",user="admin",time="12:00PM")