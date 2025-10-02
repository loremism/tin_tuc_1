from django.db import models

# Create your models here.
class News(models.Model):
    CATEGORY_CHOICES = [
        ('Business', 'Business'),
        ('Politics', 'Politics'),
        ('Health', 'Health'),
        ('Travel', 'Travel'),
        # Thêm category khác nếu cần
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)  # dùng cho URL
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Business')
    image = models.ImageField(upload_to='static/img/')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100, default='Admin')

    def __str__(self):
        return self.title

class FeaturedNews(models.Model):
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to='static/img/')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title