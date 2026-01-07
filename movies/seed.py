import os
import django

# Django ayarlarını yükle
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
django.setup()

from movies.models import Movie, Category
from datetime import date

def seed_data():
    # Önce kategorileri oluştur
    action, _ = Category.objects.get_or_create(name="Aksiyon", slug="aksiyon")
    sci_fi, _ = Category.objects.get_or_create(name="Bilim Kurgu", slug="bilim-kurgu")
    drama, _ = Category.objects.get_or_create(name="Dram", slug="dram")

    movies_data = [
        {
            "title": "Inception",
            "description": "Rüyalar içinde rüya gören bir hırsızın hikayesi.",
            "imdb_rating": 8.8,
            "category": sci_fi,
            "trailer_url": "https://www.youtube.com/embed/YoHD9XEInc0"
        },
        {
            "title": "The Dark Knight",
            "description": "Batman, Joker'e karşı Gotham'ı koruyor.",
            "imdb_rating": 9.0,
            "category": action,
            "trailer_url": "https://www.youtube.com/embed/EXeTwQWrcwY"
        },
        {
            "title": "Interstellar",
            "description": "İnsanlığın geleceği için uzayda yolculuk.",
            "imdb_rating": 8.7,
            "category": sci_fi,
            "trailer_url": "https://www.youtube.com/embed/zSWdZVtXT7E"
        },
        {
            "title": "Forrest Gump",
            "description": "Hayat bir kutu çikolata gibidir.",
            "imdb_rating": 8.8,
            "category": drama,
            "trailer_url": "https://www.youtube.com/embed/bLvqoHBptjg"
        }
    ]

    for data in movies_data:
        # Eğer film zaten yoksa oluştur
        Movie.objects.get_or_create(
            title=data['title'],
            defaults={
                'description': data['description'],
                'imdb_rating': data['imdb_rating'],
                'category': data['category'],
                'release_date': date(2023, 1, 1),
                'trailer_url': data['trailer_url'],
                'is_active': True,
                'image': 'movies/default_poster.jpg' # Varsayılan bir resim adı
            }
        )
    print("Filmler başarıyla eklendi!")

if __name__ == '__main__':
    seed_data()