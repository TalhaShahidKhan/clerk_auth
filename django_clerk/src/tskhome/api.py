from django.http import JsonResponse

from helpers.my_clerk import (
    get_clerk_user_id_form_requst,
    update_or_create_clerk_user,
    api_login_required,
)


@api_login_required
def hello_world_api_view(request):
    user = request.user
    print(user)
    return JsonResponse(
        {"first_name": user.first_name, "id": user.id, "seccess": "true"}
    )
