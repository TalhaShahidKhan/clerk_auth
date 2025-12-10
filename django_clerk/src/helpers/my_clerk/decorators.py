from django.http import JsonResponse

from functools import wraps


def api_login_required(view_function):
    @wraps(view_function)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"details": "Auth Required"})
        return view_function(request, *args, **kwargs)

    return _wrapped_view
