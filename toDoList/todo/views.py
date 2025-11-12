from django.shortcuts import render, redirect, get_object_or_404 

from django.contrib.auth.decorators import login_required
from .models import List
from . import forms 

# Create your views here.
# from django.http import HttpResponse


# def index(request):
#     return HttpResponse("Hello, world. You're at the polls index.")
@login_required(login_url='users:login')
def todo_view(request):
    if request.method == 'POST':
        form = forms.CreateList(request.POST)
        if form.is_valid():
            newForm = form.save(commit=False)
            newForm.userId = request.user
            newForm.save()
            # print(" form submitted successfully")
            return redirect('todo:list')
    else:
        form = forms.CreateList()

    return render(request, 'todopage.html', {form:form})


def todo_all(request):
    todos = List.objects.filter(userId=request.user)
    return render(request, 'todopage.html', {'todos': todos})


def edit_todo(request,pk):
    edited = get_object_or_404(List, pk=pk, userId = request.user)
    if request.method == "POST":
        newName = request.POST.get('name')
        edited.name = newName
        edited.save()
        return redirect('todo:list')

    return render(request, 'editTodoPage.html', {'list': edited})

    
#To delete from the list 
def delete_todo(request,pk):
    list = get_object_or_404(List, pk = pk, userId=request.user)
    list.delete()
    return redirect('todo:list')
    