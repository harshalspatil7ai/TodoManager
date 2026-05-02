from django.shortcuts import render,redirect
from todolist.models import Task
from todolist.forms import TaskForm
from todolist.forms import TaskForm
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required


def homepage(request):
    return render(request,"main.html",{})

@login_required
def todolist(request):
    if request.method =="POST":
       form_data = TaskForm(request.POST or None)
       if form_data.is_valid():
           instance= form_data.save(commit=False)
           instance.owner=request.user
           instance.save()
           messages.success(request,"Task added Successfully")
           return redirect("todolist")
        
    all_task=Task.objects.filter(owner=request.user)
    paginator=Paginator(all_task,5)
    page = request.GET.get("page")
    
    all_task = paginator.get_page(page)
    context = {
        'page':'todolist',
        "all_task":all_task
    }
    return render(request,"todolist.html",context)
@login_required
def delete_task(request,task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner==request.user:
        task_obj.delete()
        messages.success(request,f"Task - {task_obj.task} deleted.")
    else:
        messages.error(request,"Acess Denied")
    return redirect ("todolist")
@login_required
def edit_task(request,task_id): 
    task_obj=Task.objects.get(id=task_id)
     
    if request.method =="POST":
        form_data=TaskForm(request.POST or None,instance=task_obj)
        if form_data.is_valid():
           form_data.save()
           messages.success(request,"Task Updated") 
           return redirect("todolist")
        messages.success(request,"Error Encountered in Task Updation") 
    context ={
        'task_obj':task_obj
    }
    return render(request,"edit.html",context)
def contact(request):
    context = {
        'page':'contact'
    }
    return render(request,"contact.html",context)

def about(request):
    context = {
        'page':'about'
    }
    return render(request,"about.html",context)
@login_required
def complete_task(request,task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner==request.user:
        task_obj.is_completed =True
        task_obj.save()
        messages.success(request,"Status Changed")
    else:
      messages.error(request,"You are not to allowed to Changed")
    return redirect("todolist") 
@login_required
def pending_task(request,task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.owner==request.user:
        task_obj = Task.objects.get(id=task_id)
        task_obj.is_completed =False
        task_obj.save()
        messages.success(request,"Status Changed")
    else:
      messages.error(request,"You are not to allowed to Changed")
    return redirect("todolist") 