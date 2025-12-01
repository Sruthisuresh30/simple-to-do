from django.shortcuts import render,redirect
from .models import Todo
from .forms import TodoForm



def home(request):
    task=Todo.objects.all()
    form=TodoForm()
    if request.method == 'POST':
        form =TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request,'home.html',{'form':form,'task':task})

def delete_task(request,id):
    task=Todo.objects.get(id=id)
    task.delete()
    return redirect('/')  
def edit_task(request, id):
    task = Todo.objects.get(id=id)
    form = TodoForm(instance=task)

    if request.method == "POST":
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request, 'edit.html', {'form': form})
