'''
def count_no(n):
    count = 0
    while count <= n:
        yield count
        count+=1

numbers = int(input())
vals = count_no(numbers)
for i in vals:
    print(i)
'''

#2

# def read_file():
#     with open("text.txt","r") as file:
#         for line in file:
#             yield line

# val = read_file()
# for line in val:
#     print(line)

def read_file():
    with open("text.txt","r") as file:
        for line in file:
            print(line)
                  
read_file()