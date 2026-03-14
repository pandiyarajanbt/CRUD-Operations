import graphene

# User APP
from users.schema import UserMutation
from users.schema import UserQuery

# Subscriptions
from subscriptions.schema.mutation import SubscriptionMutation
from subscriptions.schema.types import SubscriptionQuery


class Query(UserQuery, SubscriptionQuery, graphene.ObjectType):
    pass
    

class Mutation(UserMutation, SubscriptionMutation, graphene.ObjectType):
    pass 


schema = graphene.Schema(query=Query, mutation=Mutation)