import os
import django
import requests
from datetime import datetime

# Django ayarlarını yükle
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from movies.models import Movie, Category

def film_cek():
    API_KEY = "35905528f6079b02d6a84330ff5c31f3"
    # Popüler filmleri Türkçe olarak çekiyoruz
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=tr-TR&page=1"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Varsayılan bir kategori oluşturalım
        kategori, _ = Category.objects.get_or_create(name="Popüler", slug="populer")

        for item in data['results']:
            # Resim yolunu oluştur
            resim_yolu = f"https://image.tmdb.org/t/p/w500{item['poster_path']}"
            
            # Yayın tarihini düzenle (Boş gelirse bugünü yaz)
            tarih_str = item.get('release_date', '2024-01-01')
            if not tarih_str:
                tarih_str = '2024-01-01'
            
            # Veritabanına kaydet (Eğer film zaten varsa güncelleme, yoksa ekle)
            movie, created = Movie.objects.get_or_create(
                title=item['title'],
                defaults={
                    'description': item['overview'],
                    'imdb_rating': item['vote_average'],
                    'category': kategori,
                    'release_date': tarih_str,
                    'is_active': True,
                    'image': resim_yolu  # Dikkat: URLField kullandığını varsayıyorum
                }
            )
            if created:
                print(f"Eklendi: {item['title']}")
            else:
                print(f"Zaten var: {item['title']}")
                
        print("\n--- İşlem başarıyla tamamlandı! ---")
    except Exception as e:
        print(f"Hata oluştu: {e}")

if __name__ == "__main__":
    film_cek()