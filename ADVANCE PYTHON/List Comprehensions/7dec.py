'''
strings = [
    "abc123",
    "hello456world",
    "789",
    "test"
]

nums = [j for i in strings for j in i if j.isdigit()]
print(nums)
'''
#here to use nested loop we must use for then for the if .

#nested list:

listx = [[x,x+1] for x in range(1,11)]
print(listx)