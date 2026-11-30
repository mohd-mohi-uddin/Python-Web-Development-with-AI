student = {}

student.update({"name":"asim","age":22,"rollno":"5b0"})

print(student)

student["city"] = "hyderabad"

print(student)

student.pop("city") #also use popitem

print(student)

print(student.items()) #this gives a [(),()]




#traversing in dict:
student = list(student)
print(student)
i = 0
while i < len(student):
    print(student[i])
    i+=1