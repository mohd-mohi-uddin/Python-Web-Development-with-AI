# a = int(input(":"))
# b = int(input(":"))
# li = [1,2,4,5,6,7,8]

# try:
#     print(a/b)
#     print(li[7])
# except ZeroDivisionError:
#     print("zero division is not allowed")
# except IndexError:
#     print("index out of range")

# else:
#     print("no exception occured")
# finally:
#     print("program executed")



#nested try and raise keyword:
'''
try:
    age = int(input())
    try:
        if age < 18:
            raise Exception("enter age more than 18")
        else:
            print("eligible for vote")
    except Exception as e:
        print(e)
except Exception as e:
    print(e)       

'''

#custom exceptions:

'''
class InvalidMarks(Exception):
    pass

marks = int(input())

try:
    if marks < 0 or marks > 100:
        raise InvalidMarks("use marks between 0 to 100")
    else:
        print("marks:", marks)
except InvalidMarks as i:
    print(i)
    '''


#calculator:
'''
# def mul(a,b):
#     print(a*b)

# def div(a,b):
#     try:
#         if b == 0:
#             raise ZeroDivisionError("exception raised, zero division error")
#         else:
#             print(a/b)
#     except ZeroDivisionError as z:
#         print(z)


# def add(a,b):
#     print(a+b)

# def sub(a,b):
#     print(a-b)

# def calculate(operation):
#     try:
#         a = float(input("enter a value: "))
#         b = float(input("enter a value: "))

#         operation(a,b)

#     except ValueError:
#         print("enter a numerical value")
#     finally:
#         print("program ended")

# calculate(div)



# a = 4
# a = float(a)
# print(type(a))



'''

# stringx ="21.5"
# stringx = float(stringx)
# print(type(stringx))



char =input("Enter a string: ")
stringx = "mohiuddin"
count =0

for i in stringx:
    if i == char:
        count+=1

print(count)


