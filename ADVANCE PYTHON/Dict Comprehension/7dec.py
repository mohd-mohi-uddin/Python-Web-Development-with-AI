'''

nested_dict = {i:{j*i for j in range(1,4)} for i in range(1,4)}
print(nested_dict)

api_response = [
{'user_id': 1, 'activities': ['login', 'view_page']},
{'user_id': 2, 'activities': ['signup', 'login']},
{'user_id': 3, 'activities': ['logout']}
]

output = {print(x["activities"]) for x in api_response}
'''
from collections import Counter

actions = [
{'action': 'login'},
{'action': 'view'},
{'action': 'login'},
{'action': 'purchase'},
{'action': 'view'},
{'action': 'view'}
]

res = Counter{x['action'] for x in actions}

print(res)