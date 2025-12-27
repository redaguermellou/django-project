from graphene import ObjectType, String, List, Field, ID
from .models import Project

class ProjectType(ObjectType):
    id = ID()
    name = String()
    description = String()
    users = List('UserType')  # Assuming a UserType is defined in the users schema

class Query(ObjectType):
    all_projects = List(ProjectType)

    def resolve_all_projects(self, info):
        return Project.objects.all()

schema = graphene.Schema(query=Query)