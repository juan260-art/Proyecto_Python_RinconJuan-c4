from utils import load_data, save_data

def registrar_camper():
    
    data = load_data()
    camper = {
        "id": int(input("Ingrese el ID del camper: ")),
        "nombres": input("Ingrese el nombre del camper: "),
        "apellidos": input("Ingrese los apellidos del camper: "),
        "direccion": input("Ingrese la dirección del camper: "),
        "telefonos": {
            "celular": input("Ingrese el número de celular del camper: "),
            "fijo": input("Ingrese el número fijo del camper: ")
        },
        "estado": "inscrito",
        "riesgo": "bajo"
    }
    data["campers"].append(camper)
    save_data(data)
    print("Camper registrado exitosamente.")

def listar_campers_inscritos():
    data = load_data()
    inscritos = [c for c in data["campers"] if c["estado"] == "inscrito"]
        
    for c in inscritos:
        print(f"{c['id']} -{c['nombres']} {c['apellidos']} - estado: {c['estado']}")