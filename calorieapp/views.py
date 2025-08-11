from django.shortcuts import render, redirect
from .models import Food_item
from django.utils import timezone
# Create your views here.
def home(request):
    food_items = Food_item.objects.filter(date = timezone.now().date())
    total_calorie_count = sum(item.calories for item in food_items)
    context = {'food_items':food_items, 'total_calorie_count':total_calorie_count}
    return render(request, 'home.html', context)

def addfood(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        calories = request.POST.get('calories')
        if name and calories : 
            Food_item.objects.create(name = name, calories = calories)
            return redirect('home')

def reset(request):
    Food_item.objects.filter(date = timezone.now().date()).delete()
    return redirect('home')

def delete(request, pk):
    food_item = Food_item.objects.filter(pk = pk)
    food_item.delete()
    return redirect('home')