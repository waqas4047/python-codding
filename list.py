fruits=['banana','apple','grapss']
copyfruits=['guava','apricot','peach']
#find index of an elements
a=fruits.index("banana")
print(a)
#remove index 0 elements
fruits.pop(0)
#remove element by name
fruits.remove("apple")
#add element at the end of a list
fruits.append("orange")
print(fruits)
#add element at specific index position
fruits.insert(2,"watermellon")

print(fruits)

fruits.extend(copyfruits)
print(fruits)



fruits.sort()
print(fruits)

#make copy of a list
mylist=copyfruits.copy()
print(mylist)



