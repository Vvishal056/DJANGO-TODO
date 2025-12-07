from django.shortcuts import render , redirect
from .models import TodoItem

from django.shortcuts import get_object_or_404

# Create your views here.
def home(request):
  todos  = TodoItem.objects.all().order_by('-id')
 
  return render (request ,'todo_list/index.html',{'todos':todos})


def create_todo(request):
  if request.method == "POST":
    title = request.POST.get('title')
    description = request.POST.get('description')
    TodoItem.objects.create(title = title, description = description)
    return redirect('home')
  return render('/')



def complete_todo(request, todo_id):
    todo = get_object_or_404(TodoItem, id=todo_id)
    todo.complete = True
    todo.save()
    return redirect('home')

def delete_todo(request, todo_id):
    todo = get_object_or_404(TodoItem, id=todo_id)
    todo.delete()
    return redirect('home')
