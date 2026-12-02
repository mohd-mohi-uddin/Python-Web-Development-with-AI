'''
with open("file.txt","w") as file:
    contents = file.write("helloworld")

with open("file.txt","a") as file:
    contents = file.write("\nhelloasim")

with open("file.txt", "a") as file:
    file.write("\nhellomohi")

with open("file.txt","r") as file:
    print(file.read())

with open("file.txt","r") as file:
    print(len(file.readlines()))


import os
os.remove("file.txt")
'''

#binary:

'''
data = b"helloworld"
with open("text.bin","wb") as file:
    contents = file.write(data)

with open("text.bin","rb") as file:
    print(file.read())
'''

#csv:
import csv

students =[
    ["name","age","class"],
    ["asim",22,"btech"],
    ["mohi",22,"bcom"]
]

with open("students.csv","w",newline="") as f:
    csv_writer = csv.writer(f)
    csv_writer.writerows(students)

with open("students.csv","r") as f:
    contents = f.read()
    for i in contents:
        print(i,end="")