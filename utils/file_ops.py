import json

FILE = "data.json"

def save_data(data):
    try:
        with open(FILE, "w") as f:
            json.dump(data, f)
    except:
        print("Error saving file")

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []