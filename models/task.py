class Task:
    def __init__(self, id, title):
        self.id = id
        self.title = title
        self.completed = False


class TaskModel:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add(self, title):
        task = Task(self.next_id, self._validate(title))
        self.tasks.append(task)
        self.next_id += 1

    def get_all(self):
        return self.tasks

    def update(self, id, title):
        self._find(id).title = self._validate(title)

    def toggle(self, id):
        task = self._find(id)
        task.completed = not task.completed

    def delete(self, id):
        self.tasks.remove(self._find(id))

    def _find(self, id):
        for task in self.tasks:
            if task.id == id:
                return task
        raise ValueError("La tarea no existe.")

    def _validate(self, title):
        if not title.strip():
            raise ValueError("El título no puede estar vacío.")
        return title.strip()