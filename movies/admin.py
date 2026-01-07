from django.contrib import admin
from .models import Category, Movie, Comment

# Kategorileri panelde göster
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)} # İsim yazınca slug otomatik oluşur

# Filmleri panelde göster
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'imdb_rating', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'description')

# Yorumları panelde göster
admin.site.register(Comment)