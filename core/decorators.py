from functools import wraps
from django.core.exceptions import PermissionDenied


def role_required(role):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied('Authentication required.')
            if not hasattr(request.user, 'profile') or request.user.profile.role != role:
                raise PermissionDenied('You do not have permission to access this page.')
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator
