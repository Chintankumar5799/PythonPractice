print("Hello"
      )

name="Chintan"

print(name[2:4])
# id=9
# marks=3.8
# print(name,id,marks)
# print (type(name),type(id),type(marks))

listTyp=[2,6,5.7,"Hello"]
print(listTyp)

listTyp1=[4,7]

listTyp.append("xzo")
# to remove element write .remove and to remove index then use pop.
listTyp.remove(5.7)
listTyp.extend(listTyp1)
print(listTyp)

dictionaryTyp={"key":"value","key1":"value1", "key2":"value2","key3":[1,3,6,"test",8,"data"]}
print(dictionaryTyp)

setTyp={1,6,2,2,4,6,2}
setTyp.add(1)
print(setTyp)

tupleTyp=(1,2,3,4,5)
print(tupleTyp)

if 0.55<3:
      print("true")
else:
      print("false")


for i in dictionaryTyp:
      print(f"{i} {dictionaryTyp[i]}")

x=10
if x:
      print("not empty")
else:
      print("empty")


y=3

while y<=5:
      print(y)
      y=y+1
print(y)

n=7
i=0
total=0
for i in range(n+1):
      total+=i
      i+=1
print(total)


# here -1 or second method is excluded
for i in range(5,-1,-1):
      print(i)

#loop with [start,stop, step]
c="My name is Chintan"
print(c[0::3])
# or
for i in c[0::3]:
      print(i)


# x,y=int(input("Enter number").split(" "))
# print(x+" "+y)

mix_list=[3,22,1,11,2,8,3,14]
# mix_list[3:]=['two','three']
# print(mix_list)

# mix_list.insert(10,"PQ")
print(mix_list)


print([i for i in mix_list if i%2 == 0])