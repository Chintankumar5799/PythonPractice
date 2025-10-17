add =lambda x,y:x+y
print(add(3,4))

# Sort list of tuples here, it sort based on x[1] so, for this case value
pairs=[(1,4),(-5,2),(8,1)]
sorted_Pairs=sorted(pairs,key=lambda x:x[1])
print(sorted_Pairs)

nums=[1,2,3,4,5]
print(list(map(lambda x:x*2,nums)))

print(list(filter(lambda x:x%2==0,nums)))

# Sorted by length
print(sorted(["apple","banana","orange","grape"],key=len))
