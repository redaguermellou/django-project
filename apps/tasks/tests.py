from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title="Test Task",
            description="This is a test task.",
            status="Pending"
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.description, "This is a test task.")
        self.assertEqual(self.task.status, "Pending")

    def test_task_str(self):
        self.assertEqual(str(self.task), "Test Task")  # Assuming the __str__ method returns the title

    def test_task_status_update(self):
        self.task.status = "Completed"
        self.task.save()
        self.assertEqual(self.task.status, "Completed")