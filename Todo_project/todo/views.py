from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.http import HttpResponse
from django.http import JsonResponse
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm ,TodoForm
from .models import Todo


# def home(request):
#     return render(request, 'todo/index.html')

@login_required(login_url='login')
def home(request):
    # ✅ Fetch all TODOs that belong to the logged-in user
    todos = Todo.objects.filter(user=request.user).order_by('-date')

    # ✅ If user submits the form (POST)
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user  # ✅ Link todo to user
            todo.save()
            return redirect('home')  # Refresh the page
    else:
        form = TodoForm()  # Empty form for GET request

    return render(request, 'todo/index.html', {'form': form, 'todos': todos})


def delete_todo(request, id):
    Todo.objects.get(id=id, user=request.user).delete()
    return redirect('home')


def toggle_status(request, id):
    todo = Todo.objects.get(id=id, user=request.user)
    todo.status = 'C' if todo.status == 'P' else 'P'
    todo.save()
    return redirect('home')

# def register_user(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('login')  # or your desired page
#     else:
#         form = UserCreationForm()
#     return render(request, 'todo/register.html', {'form': form})

 # import your custom form

def register_user(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'todo/register.html', {'form': form})


def login_user(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')  # Match input field name
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('home')  # redirect to a dashboard/home page
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'todo/login.html')

    

def logout_user(request):
    logout(request)
    return redirect('login')
