'''1. Write a Python program and calculate the mean of the below dictionary.
test_dict = {"A": 6, "B": 9, "C": 5, "D": 7, "E": 4}
'''
test_dict = {"A": 6, "B": 9, "C": 5, "D": 7, "E": 4}
sum_of_values = 0
for i in test_dict:
    sum_of_values += test_dict[i]

mean_of_values = sum_of_values/len(test_dict)
print("mean:", mean_of_values)

'''2. Write a Python script to concatenate the following dictionaries to create a new one.
Sample Dictionary:

dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}
'''
dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

dict4 = dic1|dic2|dic3
print(dict4)

'''
3. Write a Python program to get the key, value and item in a dictionary.

Input:

dict_num = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
'''
dict_num = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

for i in dict_num:
    print(i,dict_num[i])

for i in dict_num.keys():
    print(i)

for i in dict_num.values():
    print(i)

for i in dict_num.items():
    print(i)

'''
Question 4: Write a Python program to remove empty items (None) from a dictionary.
Input:

input_dict = {1: 10, 2: 20, 3: None, 4: 40, 5: None, 6: 60}
'''
input_dict = {1: 10, 2: 20, 3: None, 4: 40, 5: None, 6: 60}

result = {key: value for key, value in input_dict.items() if value != None}

print("Dictionary with Empty Items Dropped:")
print(result)
