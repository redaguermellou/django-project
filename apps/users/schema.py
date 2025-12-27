from graphene import ObjectType, String, List, Field, Mutation
from .models import User  # Assuming User is the model defined in models.py

class UserType(ObjectType):
    id = String()
    username = String()
    email = String()

class Query(ObjectType):
    users = List(UserType)

    def resolve_users(self, info):
        return User.objects.all()

class CreateUser(Mutation):
    class Arguments:
        username = String(required=True)
        email = String(required=True)

    user = Field(UserType)

    def mutate(self, info, username, email):
        user = User(username=username, email=email)
        user.save()
        return CreateUser(user=user)

class Mutation(ObjectType):
    create_user = CreateUser.Field()

schema = Schema(query=Query, mutation=Mutation)