from utils import load_data

def campers_bajo_rendimiento():
    data = load_data()
    en_riesgo = [c for c in data ["campers"] if c["riesgo"] == "alto" ]
    print("campers en riesgo:")
    for c in en_riesgo:
        print(f"{c['id']} - {c['nombres']} {c['apellidos']}")


def listar_asignaciones():
    data = load_data()
    print("DEBUG -> contenido de matriculas:", data["matriculas"])
    if not data["matriculas"]:
        print("No hay asignaciones registradas.")
        return
    for m in data["matriculas"]:
        print(f"camper: {m['camper_id']} | trainer: {m['trainer_id']} |ruta: {m['ruta']}")

        

