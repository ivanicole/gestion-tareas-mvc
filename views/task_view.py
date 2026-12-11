class TaskView:
    def menu(self):
        print("\n===== GESTIÓN DE TAREAS (MVC) =====")
        print("1. Registrar\n2. Consultar\n3. Editar")
        print("4. Cambiar estado\n5. Eliminar\n6. Salir")
        return input("Opción: ")

    def ask_title(self):
        return input("Título: ")

    def ask_id(self):
        return input("ID de la tarea: ")

    def show_tasks(self, tasks):
        if not tasks:
            print("No existen tareas.")
        for t in tasks:
            status = "Completada" if t.completed else "Pendiente"
            print(f"{t.id}. {t.title} - {status}")

    def message(self, text):
        print(text)