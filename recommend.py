# simple fashion recommendation system

data = [
    {"item": "black dress", "color": "black", "style": "party"},
    {"item": "white shirt", "color": "white", "style": "casual"},
    {"item": "blue jeans", "color": "blue", "style": "casual"},
    {"item": "red gown", "color": "red", "style": "party"},
    {"item": "black top", "color": "black", "style": "casual"}
]

def recommend(input_item):
    print("Input:", input_item["item"])
    print("Suggestions:")

    for d in data:
        score = 0

        if d["color"] == input_item["color"]:
            score += 1
        if d["style"] == input_item["style"]:
            score += 1

        if score >= 1 and d["item"] != input_item["item"]:
            print("-", d["item"])

# test
user_input = {"item": "black dress", "color": "black", "style": "party"}
recommend(user_input)
