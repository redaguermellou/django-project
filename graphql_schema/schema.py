from graphene import Schema
from apps.users.schema import UserQuery
from apps.projects.schema import ProjectQuery
from apps.tasks.schema import TaskQuery

class Query(UserQuery, ProjectQuery, TaskQuery):
    pass

schema = Schema(query=Query)