from models.task import TaskModel
from views.task_view import TaskView
from controllers.task_controller import TaskController

TaskController(TaskModel(), TaskView()).run()