from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout


def register(request):
    """Регистрация нового пользователя через стандартную форму Django."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


def logout_view(request):
    """Выход из системы с перенаправлением на страницу входа."""
    logout(request)
    return redirect('accounts:login')
