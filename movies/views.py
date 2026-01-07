from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Film Listesi ve AJAX Arama
def movie_list(request):
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    movies = Movie.objects.filter(is_active=True)

    if query:
        movies = movies.filter(title__icontains=query)
    
    if category_slug:
        movies = movies.filter(category__slug=category_slug)
    
    # AJAX Kontrolü
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'movies/movie_list_partial.html', {'movies': movies})
    
    categories = Category.objects.all()
    return render(request, 'movies/index.html', {
        'movies': movies,
        'categories': categories,
        'current_category': category_slug
    })

# Film Detay ve Koltuk Seçimi
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movies/detail.html', {'movie': movie})

# Yeni Kullanıcı Kaydı
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('movie_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})