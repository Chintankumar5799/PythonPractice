from functools import wraps


def decor_method(func):
    @wraps(func)
    def decor_fun(*args, **kwargs):
        '''decor string for decor_function'''
        print("Decor fun")
        func(*args, **kwargs)
    return decor_fun

@decor_method
def greeting(a):
    '''doc string for greeting'''
    print( f"hello {a}")

greeting(8)
# in below function it print doc string for decor even we call it for greeting. To solve that we use wrap/
print(greeting.__doc__)
