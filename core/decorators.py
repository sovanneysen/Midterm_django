from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def login_required_custom(view_func):
    """Decorator to check if user is logged in via session"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'user_id' not in request.session:
            messages.error(request, 'Please login first!')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

def logout_required(view_func):
    """Decorator to prevent logged-in users from accessing login page"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'user_id' in request.session:
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper