#-------- fun as an argument ---------------
def greet(name):
    return f"Hello, {name}!"
def welcome(func,name):
    message=func(name)
    print(message)

welcome(greet,"user")


def suqare(x):
    return x*x

def cube(x):
    return x*x*x

def calcualte(func,number):
    return func(number)

print(calcualte(suqare,3))
print(calcualte(cube,4,))


#----------- Returning function -----------
def outer():
    def inner():
        print("inner")
    return inner

myfunc=outer()
myfunc()



def greeter(name):
    def english(name):
        return f"Hello, {name}!"
    def hindi(name):
        return f"Namaste, {name}!"

    if(name=="en"):
        return english
    elif  (name=="hi"):
        return hindi
    else:
        print("Select fomr available language")

english_greet=greeter("en")
hindi_greet=greeter("hi")

print(english_greet("Tom"))
print(hindi_greet("Jerry"))


# -------- Combine function ------------


def make_multiplier(n):
    def multiplier(x):
         return x*n
    return multiplier

def apply_function(func,value):
    return func(value)

result=apply_function(make_multiplier(3),10)
print(result)