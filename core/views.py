from django.shortcuts import render, redirect
from django.contrib import messages
from .decorators import login_required_custom, logout_required
import json

# Sample user data (hardcoded for authentication)
VALID_USERS = {
    'admin': '12345',
    'user': 'password'
}

@logout_required
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if username in VALID_USERS and VALID_USERS[username] == password:
            request.session['user_id'] = username
            request.session['username'] = username
            messages.success(request, f'Welcome back, {username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'core/login.html')

@login_required_custom
def dashboard_view(request):
    context = {
        'username': request.session.get('username'),
        'apps': [
            {'name': 'StudentApp', 'url': 'student_list', 'icon': '👨‍🎓'},
            {'name': 'ScoreApp', 'url': 'score_list', 'icon': '📊'}
        ]
    }
    return render(request, 'core/dashboard.html', context)

def logout_view(request):
    if 'user_id' in request.session:
        username = request.session.get('username')
        del request.session['user_id']
        del request.session['username']
        messages.success(request, f'Goodbye, {username}! See you soon.')
    return redirect('login')

def custom_404(request, exception):
    return render(request, 'core/404.html', status=404)