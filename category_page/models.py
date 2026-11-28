from django.db import models
from slugify import slugify

# Create your models here.
class Category2(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name





class MX1_content(models.Model):
    category = models.ForeignKey(
        Category2,
        on_delete=models.CASCADE,
        related_name="contents"
    )

    title = models.CharField(max_length=255)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="content/")

    h2_1 = models.CharField(max_length=255)
    description_1 = models.TextField()

    h2_2 = models.CharField(max_length=255)
    description_2 = models.TextField()

    image_2 = models.ImageField(upload_to="content/")

    h2_3 = models.CharField(max_length=255)
    description_3 = models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    
    
    link = models.URLField(max_length=200)
    p= models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title
