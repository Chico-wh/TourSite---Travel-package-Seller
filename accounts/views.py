from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import *
from django.contrib.auth.decorators import login_required
# Create your views here.
def logout_view(request,):
    logout(request)
    return HttpResponseRedirect(reverse('main:index'))

from django.contrib.auth import login
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .forms import LoginForm

from django.contrib.auth import authenticate, login

from django.contrib.auth.hashers import check_password
from django.contrib.auth import login
from .models import User  # Certifique-se de usar o modelo de usuário correto
from django.contrib.auth import login
from django.contrib.auth.hashers import check_password
from django.shortcuts import render, redirect
from .models import User
from .forms import LoginForm
def Logout(request):
    logout(request)
    return redirect('accounts:login')
def login_view(request):
    form = LoginForm(request.POST or None)
    context = {'form': form}

    if request.method == 'POST':
        Email = request.POST.get('Email')
        password = request.POST.get('Password')

        try:
            # Obtém o usuário pelo email
            user = User.objects.get(Email=Email)
            print(user)

            # Verifica a senha usando check_password
            if check_password(password, user.Password):
                login(request, user)  # Faz login do usuário
                return redirect('home-index')
            else:
                form.add_error(None, 'Senha incorreta.')  # Mensagem de erro
        except User.DoesNotExist:
            form.add_error(None, 'Usuário não encontrado.')  # Mensagem de erro

    return render(request, 'accounts/login.html', context)
def Register(request):
    form = UserReg(request.POST)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
        else:
            print(form.errors)
            return render(request,'accounts/register.html')
    context ={
        'form':form
    }
    return render(request,'accounts/register.html',context)
@login_required
def dashboard(request):
    return render(request,'accounts/dashboard.html')

from django.views.generic.edit import UpdateView
from django.urls import reverse_lazy

class edit_profile(UpdateView):
    model = User
    fields = ['first_name', 'last_name', 'email']
    template_name = 'accounts/edit_profile.html'
    success_url = reverse_lazy('accounts:dashboard')

