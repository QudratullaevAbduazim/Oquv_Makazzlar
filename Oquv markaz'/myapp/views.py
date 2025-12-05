from django.shortcuts import render
from .models import Category, LearningCenter

def category_page(request):
    categories = Category.objects.all().order_by('-id')
    return render(request, 'categories.html', {'categories': categories})


def learning_center_page(request, pk):
    category = Category.objects.filter(pk=pk).first()
    learning_centers = LearningCenter.objects.filter(category_id=pk).order_by('-id')
    return render(request, 'learning_centre_page.html', {'category': category, 'learning_centers': learning_centers})

def detail_page(request, pk):
    learning_centre = LearningCenter.objects.filter(pk=pk).first()
    return render(request, 'detail.html', {'learning_centre': learning_centre})

