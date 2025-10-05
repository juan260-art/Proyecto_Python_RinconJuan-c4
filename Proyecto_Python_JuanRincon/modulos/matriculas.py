from utils import load_data, save_data

def asignar_matricula():
    data = load_data()
    camper_id = input("Ingrese el ID del camper: ")
    tariner_id = input("Ingrese el ID del trainer: ")
    ruta_nombre = input("ruta asignada: ")


    matricula = {
        "camper_id": camper_id,
        "tariner_id": tariner_id,
        "ruta": ruta_nombre,
        "fecha de inicio": input("fecha de inicio: "),
        "fecha_fin": input("salon:")
    }
    data["matriculas"].append(matricula)
    print("matricula asignada exitosamente.")