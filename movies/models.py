from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.TextField()
    release_date = models.DateField()
    imdb_rating = models.FloatField(
        validators=[MinValueValidator(1.0), MaxValueValidator(10.0)]
    )
    trailer_url = models.URLField(blank=True, help_text="YouTube embed linkini giriniz (Örn: https://www.youtube.com/embed/kod)")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='movies')
    is_active = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=150.00)
    duration = models.IntegerField(default=120)
    def __str__(self):
        return self.title

class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    user_name = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.movie.title}"