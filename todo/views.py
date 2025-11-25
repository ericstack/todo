from  django . shortcuts  import  render, redirect
from django.contrib.auth.models import User
from todo import models
from todo.models import TODOO
from django.contrib.auth import authenticate,login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='/loginn')
def home(request):
    return render(request,'signup.html')

def signup(request):
    if request.method == 'POST':
        fnm=request.POST.get('fnm')
        emailid=request.POST.get('emailid')
        pwd=request.POST.get('pwd')
        # print(fnm,emailid,pwd)
        my_user=User.objects.create_user(fnm,emailid,pwd)
        my_user.save()
        return redirect('/login')
    
    return render(request, 'signup.html')

def loginn(request):
    if request.method =='POST':
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')
        print(fnm,pwd)
        user = authenticate(request,username=fnm,password=pwd)
        if user is not None:
            login(request,user)
            return redirect('/todo')
        else:
            return redirect('/login')
    
    return render(request, 'login.html')

@login_required(login_url='/loginn')
def todo(request):
    if request.method =='POST':
        title = request.POST.get('title')
        user= request.user
        todo_item=TODOO(title=title,user=user)
        todo_item.save()
        user=request.user        
        res=models.TODOO.objects.filter(user=user).order_by('-date')
        return redirect('/todo',{'res':res})
    

    res=models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html',{'res':res,})

@login_required(login_url='/loginn')
def edit_todo(request,srno):
  
    if request.method == 'POST':
        title=request.POST.get('title')
        todo_item=models.TODOO.objects.get(srno=srno)
        todo_item.title=title
        todo_item.save()
        return redirect('/todo')
    
    obj = models.TODOO.objects.get(srno=srno)
    return render(request, 'edit_todo.html',{'obj':obj})

def delete_todo(request,srno):
    todo_item=models.TODOO.objects.get(srno=srno)
    todo_item.delete()
    return redirect('/todo')

def signout(request):
    logout(request)
    return redirect('/login')