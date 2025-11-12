from django.shortcuts import render, redirect
from .forms import UserForm
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm 
from django.contrib.auth.decorators import login_required
# Create your views here.

def register(request):
  if request.method == "POST":
    form = UserForm(data=request.POST)
    if form.is_valid():
      user = form.save(commit=False)
      user.set_password(form.cleaned_data['password'])
      user.save()
      login(request, user)
      return redirect('users:login')
    else:
      print(form.errors)
  else:
    form = UserForm()
  return render(request, 'register.html', {'form': form})
  
def login_user(request):
  if request.method == 'POST':
    form = AuthenticationForm(data=request.POST)
    if form.is_valid():
      login(request, form.get_user())
      if 'next' in request.POST:
        return redirect(request.POST.get('next'))
      else:
        return redirect('todo:list')
        #print("login successful")
  else:
    form = AuthenticationForm()

  return render(request, 'login.html', {'form': form})

@login_required(login_url='users:login')
def logout_user(request):
  if request.method == 'POST':
    logout(request)
  return redirect('users:login')




