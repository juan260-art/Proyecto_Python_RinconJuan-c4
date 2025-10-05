from utils import load_data, save_data

def registrar_trainer():
    data = load_data()
    trainer = {
        "id": input("ID del trainer: "),
        "nombre": input("Nombre completo: "),
        "especialidad": input("Especialidad: ")
    }
    data["trainers"].append(trainer)
    save_data(data)
    print("Trainer registrado.")

def listar_trainers():
    data = load_data()
    for t in data["trainers"]:
        print(f"{t['id']} - {t['nombre']} ({t['especialidad']})")
