# square
squares=[i**2 for i in range(1,11)]
print(squares)

# even number
evens=[i for i in range(1,10) if i%2==0]
print(evens)

# words
words=["Abc","xyz","pQR"]
upper_word=[i.upper() for i in words]
print(upper_word)

# Matrix
matrix=[[1,2,3],[4,5,6],[7,8,9]]
print([element for lst in matrix for element in lst])

# remove vowels from vowels
test="hello world"
print([x for x in test if x.lower()  not in "aeiou"])

#  Conditional
print(["even" if x%2==0 else x for x in range(1,5) ])