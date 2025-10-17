def count_gen(num):
    while num>=1:
        yield num
        num-=1

gen=count_gen(5)
print(list(gen))