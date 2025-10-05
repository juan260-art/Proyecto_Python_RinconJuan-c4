import json

DATA_FILE = 'data.json'

def load_data():
    """cargar datos desde un archivo JSON"""
    try:
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {
            "campers": [],
            "trainers": [],
            "rutas": [],
            "matriculas": []
        }
    
def save_data(data):
    """guardar datos en un archivo JSON"""
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)