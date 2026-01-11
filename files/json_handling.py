import json

user = {
    'username': 'admin',
    'password': '',
    'email': ''
}

# convert to json
json_string = json.dumps(user)
print(json_string)

decoded = json.loads(json_string)
print(decoded['username'])
