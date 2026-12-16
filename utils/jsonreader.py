import json
from pathlib import Path

def read_json(file_name):
    file_path = Path(__file__).parent.parent / "testdata" / file_name
    with open(f"C:/PythonProject/Saucedemo/testdata/{file_name}","r") as f:
        reader = json.load(f)
        return reader