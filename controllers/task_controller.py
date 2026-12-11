class TaskController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        while True:
            option = self.view.menu()
            if option == "6":
                break
            try:
                self.handle(option)
            except ValueError as error:
                self.view.message(f"Error: {error}")

    def handle(self, option):
        if option == "1":
            self.model.add(self.view.ask_title())
            self.view.message("Tarea registrada.")
        elif option == "2":
            self.view.show_tasks(self.model.get_all())
        elif option == "3":
            id = self.read_id()
            self.model.update(id, self.view.ask_title())
            self.view.message("Tarea editada.")
        elif option == "4":
            self.model.toggle(self.read_id())
            self.view.message("Estado actualizado.")
        elif option == "5":
            self.model.delete(self.read_id())
            self.view.message("Tarea eliminada.")
        else:
            self.view.message("Opción no válida.")

    def read_id(self):
        text = self.view.ask_id()
        if not text.isdecimal():
            raise ValueError("El ID debe ser un número.")
        return int(text)