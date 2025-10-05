import campers, trainers, rutas, cordinador, matriculas, reportes


def menu():
    while True:
        print("\n CAMPUSLANDS ERP")
        print("1. Registrar Camper")
        print("2. Listar Campers Inscritos")
        print("3. Registrar Trainer")
        print("4. Listar Trainers")
        print("5. Crear Ruta")
        print("6. Listar Rutas")
        print("7. Registrar Notas Camper")
        print("8. Asignar matricula")
        print("9. Reporte bajo rendimiento")
        print("10. reporte asignaciones")
        print("0. Salir")

        opcion = input("seleccione una opción: ")
        if opcion == "1": campers.registrar_camper()
        elif opcion == "2": campers.listar_campers_inscritos()
        elif opcion == "3": trainers.registrar_trainer()
        elif opcion == "4": trainers.listar_trainers()
        elif opcion == "5": rutas.crear_ruta()
        elif opcion == "6": rutas.listar_rutas()
        elif opcion == "7": cordinador.registrar_notas_camper()
        elif opcion == "8": matriculas.asignar_matricula()
        elif opcion == "9": reportes.campers_bajo_rendimiento()
        elif opcion == "10": reportes.listar_asignaciones()
        elif opcion == "0":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()