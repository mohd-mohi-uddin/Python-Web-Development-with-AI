#natural numbers from 1 to 10:

'''
nums = [i for i in range(1,11)]
print(nums)

nums = [i**2 for i in range(1,11)]
print(nums)

even = [i for i in range(1,21) if i%2==0]
print(even)

odd = [i for i in range(0,20) if i%2!=0]
print(odd)


prices = [120,85,150,70,200,95]

new_prices = [x*0.20 if x > 100 else x for x in prices]
print(new_prices)



users = [
{"name": "Alice", "email": "alice@example.com", "active": True},
{"name": "Bob", "email": "bob@example.com", "active": False},
{"name": "Charlie", "email": "charlie@example.com", "active": True},
]

active_users = [x["name"] for x in users if x["active"] == True]
print(active_users)


results = [
(1, 'Alice', 'Developer'),
(2, 'Bob', 'Designer'),
(3, 'Charlie', 'Manager'),
]
keys = ['id', 'name', 'role']

new_results = [dict(zip(keys, x)) for x in results]

print(new_results)

'''

employees = [
    {"name": "John Doe", "department": "Sales"},
    {"name": "Jane Smith", "department": "Marketing"},
    {"name": "Emily Johnson", "department": "Sales"},
    {"name": "Michael Brown", "department": "HR"}
]
names = [x["name"].upper() for x in employees if x["department"] == "Sales"]
print(names)