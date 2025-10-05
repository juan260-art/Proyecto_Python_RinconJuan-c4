from utils import load_data, save_data

def crear_ruta():
    data = load_data()
    ruta = {
        "nombre": input("Ingrese el nombre de la ruta: "),
        "nombre": input("Ingrese el nombre de la ruta: "),
        "modulos": [
            "fundamentos de programacion",
            "programacion formal",
            "programacion web",
            "bases de datos",
            "bakend",
        ]
    }
    data["rutas"].append(ruta)
    save_data(data)
    print("Ruta creada exitosamente.")

def listar_rutas():
    data = load_data()
    for r in data["rutas"]:
        print(f"Ruta: {r['nombre']} - Módulos: {', '.join(r['modulos'])}")

