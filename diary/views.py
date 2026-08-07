from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Diary, Mentor, Intern, Task
from .forms import DiaryForm, MentorForm, InternForm, TaskForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# from rest_framework.authtoken.models import Token


def home(request):
    diaries = Diary.objects.all().order_by('-created_at')

    return render(request, 'diary/home.html', {
        'diaries': diaries
    })


def add_diary(request):

    if request.method == 'POST':
        form = DiaryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = DiaryForm()

    return render(request, 'diary/add.html', {
        'form': form
    })


def edit_diary(request, pk):

    diary = get_object_or_404(Diary, pk=pk)

    if request.method == 'POST':
        form = DiaryForm(request.POST, instance=diary)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = DiaryForm(instance=diary)

    return render(request, 'diary/edit.html', {
        'form': form
    })


def delete_diary(request, pk):

    diary = get_object_or_404(Diary, pk=pk)

    if request.method == 'POST':
        diary.delete()
        return redirect('home')

    return render(request, 'diary/delete.html', {
        'diary': diary
    })


@csrf_exempt
def api_diary_list(request):
    if request.method == 'GET':
        diaries = list(Diary.objects.values('id', 'title', 'content', 'created_at'))
        return JsonResponse(diaries, safe=False)
    
    elif request.method == 'POST':
        data = json.loads(request.body)
        diary = Diary.objects.create(title=data.get('title', ''), content=data.get('content', ''))
        return JsonResponse({'id': diary.id, 'title': diary.title, 'content': diary.content}, status=201)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def api_diary_detail(request, pk):
    try:
        diary = Diary.objects.get(pk=pk)
    except Diary.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
        
    if request.method == 'GET':
        return JsonResponse({'id': diary.id, 'title': diary.title, 'content': diary.content})
        
    elif request.method == 'PUT':
        data = json.loads(request.body)
        diary.title = data.get('title', diary.title)
        diary.content = data.get('content', diary.content)
        diary.save()
        return JsonResponse({'id': diary.id, 'title': diary.title, 'content': diary.content})
        
    elif request.method == 'DELETE':
        diary.delete()
        return JsonResponse({'message': 'Deleted successfully'}, status=204)
        
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def intern_list(request):
    interns = Intern.objects.all()
    return render(request, 'diary/intern_list.html', {'interns': interns})

def intern_add(request):
    if request.method == 'POST':
        form = InternForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('intern_list')
    else:
        form = InternForm()
    return render(request, 'diary/intern_add.html', {'form': form})

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'diary/task_list.html', {'tasks': tasks})

def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'diary/task_add.html', {'form': form})


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'diary/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'diary/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def profile_view(request):
    return render(request, 'diary/profile.html', {'user': request.user})

@csrf_exempt
def api_register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            if not username or not password:
                return JsonResponse({'error': 'Username and password required'}, status=400)
            if User.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Username already exists'}, status=400)
            user = User.objects.create_user(username=username, password=password)
            return JsonResponse({'message': 'User registered successfully', 'id': user.id}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return JsonResponse({'message': 'Logged in successfully', 'username': user.username})
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=401)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def api_intern_list(request):
    if request.method == 'GET':
        interns = list(Intern.objects.values('id', 'name', 'email', 'university', 'mentor_id', 'start_date', 'end_date'))
        return JsonResponse(interns, safe=False)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            intern = Intern.objects.create(
                name=data.get('name'),
                email=data.get('email'),
                university=data.get('university'),
                mentor_id=data.get('mentor_id'),
                start_date=data.get('start_date'),
                end_date=data.get('end_date')
            )
            return JsonResponse({'id': intern.id, 'name': intern.name, 'email': intern.email}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
            
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_intern_detail(request, pk):
    try:
        intern = Intern.objects.get(pk=pk)
    except Intern.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
        
    if request.method == 'GET':
        return JsonResponse({
            'id': intern.id, 'name': intern.name, 'email': intern.email, 
            'university': intern.university, 'mentor_id': intern.mentor_id,
            'start_date': intern.start_date, 'end_date': intern.end_date
        })
        
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            intern.name = data.get('name', intern.name)
            intern.email = data.get('email', intern.email)
            intern.university = data.get('university', intern.university)
            if 'mentor_id' in data: intern.mentor_id = data.get('mentor_id')
            if 'start_date' in data: intern.start_date = data.get('start_date')
            if 'end_date' in data: intern.end_date = data.get('end_date')
            intern.save()
            return JsonResponse({'id': intern.id, 'name': intern.name, 'message': 'Updated successfully'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
            
    elif request.method == 'DELETE':
        intern.delete()
        return JsonResponse({'message': 'Deleted successfully'}, status=204)
        
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_task_list(request):
    if request.method == 'GET':
        tasks = list(Task.objects.values('id', 'title', 'description', 'intern_id', 'status', 'due_date'))
        return JsonResponse(tasks, safe=False)
    
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            task = Task.objects.create(
                title=data.get('title'),
                description=data.get('description'),
                intern_id=data.get('intern_id'),
                status=data.get('status', 'TODO'),
                due_date=data.get('due_date')
            )
            return JsonResponse({'id': task.id, 'title': task.title, 'status': task.status}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
            
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_task_detail(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
        
    if request.method == 'GET':
        return JsonResponse({
            'id': task.id, 'title': task.title, 'description': task.description, 
            'intern_id': task.intern_id, 'status': task.status, 'due_date': task.due_date
        })
        
    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            task.title = data.get('title', task.title)
            task.description = data.get('description', task.description)
            if 'intern_id' in data: task.intern_id = data.get('intern_id')
            if 'status' in data: task.status = data.get('status')
            if 'due_date' in data: task.due_date = data.get('due_date')
            task.save()
            return JsonResponse({'id': task.id, 'title': task.title, 'message': 'Updated successfully'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
            
    elif request.method == 'DELETE':
        task.delete()
        return JsonResponse({'message': 'Deleted successfully'}, status=204)
        
    return JsonResponse({'error': 'Method not allowed'}, status=405)



# @csrf_exempt
# def api_login(request):
#     if request.method == "POST":
#         try:
#             data = json.loads(request.body)

#             username = data.get("username")
#             password = data.get("password")

#             user = authenticate(username=username, password=password)

#             if user:
#                 login(request, user)

#                 # Create token if it doesn't exist
#                 token, created = Token.objects.get_or_create(user=user)

#                 return JsonResponse({
#                     "message": "Login Successful",
#                     "user_id": user.id,
#                     "username": user.username,
#                     "token": token.key
#                 })

#             return JsonResponse(
#                 {"error": "Invalid credentials"},
#                 status=401
#             )

#         except Exception as e:
#             return JsonResponse({"error": str(e)}, status=400)

#     return JsonResponse({"error": "Method not allowed"}, status=405)