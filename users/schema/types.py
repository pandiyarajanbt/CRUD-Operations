import graphene
from graphene_django.types import DjangoObjectType, Node
from users.models import User
from graphene_django.fields import DjangoConnectionField


class UserTypes(DjangoObjectType):
    class Meta:
        model = User
        interfaces = (Node ,)
        fields = "__all__"


class UserQuery(graphene.ObjectType):
    users = DjangoConnectionField(UserTypes)