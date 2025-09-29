import json

# Open the JSON file
with open("data.json", "r") as file:
    data = json.load(file)  # Converts JSON into Python dict

# Access data
print(data)
print(data["name"])
print(data["skills"][0])
