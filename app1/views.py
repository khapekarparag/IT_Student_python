from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
from .forms import StudentForm
from .models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    return render (request, 'home.html')

@login_required(login_url="login_user")
def addData(request):
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('addData')
    else:
        form = StudentForm()
    return render(request,'addData.html',{'form':form})

@login_required(login_url='login_user')
def showData(request):
    stud = Student.objects.all()
    if request.GET.get('search'):
        stud = stud.filter(name__icontains=request.GET.get('search'))
    return render(request, 'showData.html', {'stud':stud})        


@login_required(login_url='login_user')
def deleteData(request,id):
    stud = get_object_or_404(Student,id=id)
    stud.delete()
    return redirect("showData")

@login_required(login_url='login_user')
def updateData(request,id):
    stud = get_object_or_404(Student,id=id) 
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=stud)
        if form.is_valid():
            form.save()
            return redirect('showData')
    else:
        form = StudentForm(instance=stud)
    return render(request, 'updateData.html', {'form':form}   )
# ================================================================================================================================================

def registerData(request):
    if request.method == "POST":
        firstname=request.POST.get('firstname')
        lastname= request.POST.get('lastname')
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
            return render (request, 'registerData.html', {'error': "Username already exists"} )

        User.objects.create_user(
            username=username,
            first_name=firstname,
            last_name = lastname,
            password= password,
            email = email
        )
        return redirect("registerData")
    return render (request, 'registerData.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Username does not exist")
            return redirect('login_user')
        
        user = authenticate(username=username,password=password)
        if user is None:
            messages.error(request, "invalid Password")
            return redirect('login_user')
        else:
            login(request, user)
            return redirect('home')
    return render(request,'login.html')

@login_required(login_url='login_user')
def logout_user(request):
    logout(request)
    return redirect("login_user")

def forgotPassword(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        forPass = request.POST.get('resPass')

        user = User.objects.filter(username=username).first()

        if not user:
            return render(request, 'forgot.html', {'error' : "Invalid Username"})
        
        if password != forPass :
            return render (request, 'forgot.html', {'error' : "Paswword not matched"})
        
        user.set_password(password)
        user.save()

        return redirect('home')
    return render(request,'forgot.html')