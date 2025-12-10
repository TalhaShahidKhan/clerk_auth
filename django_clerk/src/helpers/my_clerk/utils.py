import os
import httpx
from clerk_backend_api import Clerk
from clerk_backend_api.security import authenticate_request
from clerk_backend_api.security.types import AuthenticateRequestOptions
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


def get_clerk_user_id_form_requst(request):
    sdk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)
    request_state = sdk.authenticate_request(
        request,
        AuthenticateRequestOptions(authorized_parties=["http://localhost:5173"]),
    )
    if not request_state.is_signed_in:
        return None
    clerk_user_id = request_state.payload.get("sub")
    return clerk_user_id


def update_or_create_clerk_user(clerk_user_id):
    if not clerk_user_id:
        return None, None

    sdk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)

    clerk_user = sdk.users.get(user_id=clerk_user_id)
    if not clerk_user:
        return None, None

    primary_email_address_id = clerk_user.primary_email_address_id
    primary_email_address = next(
        (
            email
            for email in clerk_user.email_addresses
            if email.id == primary_email_address_id
        ),
        None,
    )

    django_user_data = {
        "first_name": clerk_user.first_name,
        "last_name": clerk_user.last_name,
        "username": clerk_user.username,
        "email": primary_email_address,
    }

    user_obj, created = User.objects.update_or_create(
        clerk_user_id=clerk_user_id, defaults=django_user_data
    )
    return user_obj, created
