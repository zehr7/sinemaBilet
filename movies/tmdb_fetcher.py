import os
import django
import requests

# Ayarları yükle
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from movies.models import Movie, Category

API_KEY = "35905528f6079b02d6a84330ff5c31f3"

def fetch_popular_movies():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=tr-TR&page=1"
    response = requests.get(url).json()

    # Önce genel bir kategori oluşturalım
    category, _ = Category.objects.get_or_create(name="Popüler", slug="populer")

    for item in response['results']:
        title = item['title']
        description = item['overview']
        rating = item['vote_average']
        # Resim yolunu tam adrese çevirelim
        image_url = f"https://image.tmdb.org/t/p/w500{item['poster_path']}"
        release_date = item['release_date']

        # Veritabanına kaydet
        movie, created = Movie.objects.get_or_create(
            title=title,
            defaults={
                'description': description,
                'imdb_rating': rating,
                'category': category,
                'release_date': release_date,
                'is_active': True,
                # Not: Bu sistemde image field URL tutmaz ama sunum için pratik yol:
                # Modeli ImageField'dan URLField'a çevirmek gerekebilir veya 
                # manuel olarak admin'den eklemeye devam edebilirsin.
            }
        )
        if created:
            print(f"Eklendi: {title}")

if __name__ == "__main__":
    fetch_popular_movies()