from utils import load_data, save_data

def registrar_notas_camper():
    data = load_data()

    # Listar campers antes de elegir
    print("\n📋 Lista de campers:")
    for c in data["campers"]:
        print(f"{c['id']} - {c['nombres']} {c['apellidos']} (Estado: {c['estado']})")

    # Pedir ID
    camper_id = int(input("\nIngrese el ID del camper: "))

    # Buscar camper por ID
    camper = next((c for c in data["campers"] if c["id"] == camper_id), None)

    if camper:
        nota_teorica = float(input("Ingrese la nota teórica: "))
        nota_practica = float(input("Ingrese la nota práctica: "))
        promedio = (nota_teorica + nota_practica) / 2

        if promedio >= 60:
            camper["estado"] = "aprobado"
            print(f"✅ Camper {camper['nombres']} aprobado con promedio {promedio:.2f}")
        else:
            camper["estado"] = "reprobado"
            print(f"❌ Camper {camper['nombres']} reprobado con promedio {promedio:.2f}")

        save_data(data)
    else:
        print("⚠️ Camper no encontrado.")
