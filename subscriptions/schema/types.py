import graphene
from graphene_django.types import DjangoObjectType
from graphene import relay
from subscriptions.models import Profile
from graphene_django.fields import DjangoConnectionField



class ProfileType(DjangoObjectType):
    class Meta:
        model = Profile
        interfaces = (relay.Node,)
        fields = "__all__"


class SubscriptionQuery(graphene.ObjectType):
    profiles = DjangoConnectionField(ProfileType)