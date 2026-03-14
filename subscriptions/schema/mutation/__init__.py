from subscriptions.schema.mutation.profile import CreateProfileMutation, UpdateProfileMutation, DeleteProfileMutation

import graphene


class SubscriptionMutation(graphene.ObjectType):
    create_profile = CreateProfileMutation.Field()
    update_profile = UpdateProfileMutation.Field()
    delete_profile = DeleteProfileMutation.Field()

    