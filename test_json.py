import json

text = '{"company": "Apple", "revenue": 391035}'

data = json.loads(text)

print(type(text))
print(type(data))
print(data["revenue"])