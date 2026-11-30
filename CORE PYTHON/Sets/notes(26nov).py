set1 = {1,2,3,"apple",22.5}

s1 ={11,11,22,22,33,33}
print(s1)

#output = {33,11,22}




s2 = set()
print(type(s2))

#use set constructor to make empty set because the empty curly braces will give you a dictionary.





# print(s1+set1)

#it does not support the concatination




print(1 in set1)

#we can use member ship operators 




#create a list and convert in set
listx = [1,2,3,3,4,5]
setx = set(listx)
print(setx)



#len
print(len(setx))



#add
#use add to add a element in the index

setx.add(100)
print(setx)



#remove
setx.remove(100)
print(setx)



#discard
setx.discard(5)
print(setx)

#discard will not throw a error if you give a wrong value.



#pop
setx.pop()
print(setx)



'''clear'''
# setx.clear()
# print(setx)




setx= list(setx)
i = 0
while i < len(setx):
    print(setx[i])
    i += 1




s3 = {2,3,4,5,6,7}
s4 = {5,7,8,9,10}

#union
print(s3.union(s4))
print(s3|s4)



#intersection
print(s3.intersection(s4))
print(s3&s4)



#difference
print(s3.difference(s4))
print(s3-s4)



#symmetruc_differnce
print(s3.symmetric_difference(s4))
print(s3^s4)



#intersection_update
print(s3.intersection_update(s4))
print(s3)

'''updates will save the resultant value in the s3
same for difference_update and symmetric_difference_update'''



#Superset
a = {1,2,3,4,5,6,7,8,9,0}
b = {1,2,3,4,5}
print(a.issuperset(b))


#subset
print(b.issubset(a))


'''there is also disjoint which is used to find unsimilar vlaues in the set. if the set has no similar values then we say the set is disjoint.
'''


#frozen set
s1 = frozenset({1,2,3,4,5})
'''it is a set having unique elements and its immutable'''


#set comprehension

sety = {x for x in range(10) if x % 2 == 0}
print(sety)






