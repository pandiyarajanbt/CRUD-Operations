import graphene
from graphene_django_cud.mutations import DjangoCreateMutation, DjangoDeleteMutation, DjangoUpdateMutation
from subscriptions.models import Profile
from subscriptions.schema.types import ProfileType


class CreateProfileMutation(DjangoCreateMutation):
    class Meta:
        model = Profile
        input = 'CreateProfileinput'
        fields = [
            "user", "name", "phone", "profile_image",
            "date_of_birth"
        ]

        readonly_fields = ["id", "created_at", "updated_at"]

class UpdateProfileMutation(DjangoUpdateMutation):
    class Meta:
        model = Profile
        lookup_field = "id"
        input = "UpdateProfileinput"
        fields = [
            "user", "name", "phone", "profile_image",
            "date_of_birth"
        ]

        readonly_fields = ["id", "created_at", "updated_at"]


class DeleteProfileMutation(DjangoDeleteMutation):
    class Meta:
        model = Profile
        lookup_field = 'id'