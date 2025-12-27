from graphene import ObjectType, String, Int, List, Field
from .models import Task

class TaskType(ObjectType):
    id = Int()
    title = String()
    description = String()
    assigned_to = String()

class Query(ObjectType):
    all_tasks = List(TaskType)

    def resolve_all_tasks(self, info):
        return Task.objects.all()

schema = graphene.Schema(query=Query)