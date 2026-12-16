import json

def read_json(filename):
    with open(f"C:/PythonProject/Saucedemo/testdata/{filename}","r") as f:
        reader = json.load(f)
        return reader