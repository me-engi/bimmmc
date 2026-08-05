from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Diary
from .forms import DiaryForm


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