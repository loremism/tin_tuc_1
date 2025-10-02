from django.shortcuts import render,get_object_or_404
from .models import *
# Create your views here.
def index(request):
    return render(request, 'index.html')
def category(request):
    return render(request, 'category.html')
def contact(request):
    return render(request, 'contact.html')
def single(request):
    return render(request, 'single.html')
def news_slider(request):
    return render(request, 'news_slider.html')
def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'news': news})
def news_slider(request):
    main_news = News.objects.all()[:3]  # 3 tin lớn
    side_news = News.objects.all()[3:7] # 4 tin nhỏ bên cạnh
    context = {
        'main_news': main_news,
        'side_news': side_news,
    }
    return render(request, 'news_slider.html', context)

def news_featured(request):
    # Lấy tất cả FeaturedNews
    featured_news = FeaturedNews.objects.all()
    return render(request, 'news_featured.html', {'featured_news': featured_news})

def featured_detail(request, pk):
    news_item = get_object_or_404(FeaturedNews, pk=pk)
    return render(request, 'featured_detail.html', {'news': news_item})

def category_detail(request):
    return render(request, 'category_detail.html')