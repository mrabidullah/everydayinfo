from django.db import models
from django.utils.html import strip_tags
from django.utils import timezone
from django.utils.text import slugify

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    show_in_navigation = models.BooleanField(default=False)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='children')
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)
    og_title = models.CharField(max_length=70, blank=True)
    og_description = models.CharField(max_length=200, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name





class Content(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="contents"
    )

    title = models.CharField(max_length=255)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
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

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:255] or "content"
            self.slug = base_slug
            suffix = 2
            while True:
                matching_slugs = Content.objects.filter(slug=self.slug)
                if self.pk is not None:
                    matching_slugs = matching_slugs.exclude(pk=self.pk)
                if not matching_slugs.exists():
                    break
                suffix_text = f"-{suffix}"
                self.slug = f"{base_slug[:255 - len(suffix_text)]}{suffix_text}"
                suffix += 1
        super().save(*args, **kwargs)
    
    
    
    
    
    
    
    
    
    #home page content hero section .....
    



class HomePage(models.Model):
    badge = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    description = models.TextField()
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)

    image = models.ImageField(upload_to="homepage/")

    featured_label = models.CharField(max_length=100)
    featured_title = models.CharField(max_length=200)

    stat_1_value = models.CharField(max_length=50)
    stat_1_label = models.CharField(max_length=100)

    stat_2_value = models.CharField(max_length=50)
    stat_2_label = models.CharField(max_length=100)

    stat_3_value = models.CharField(max_length=50)
    stat_3_label = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class DogHomepageSettings(models.Model):
    headline = models.CharField(max_length=160, blank=True, default='Good care starts with understanding your dog.')
    introduction = models.TextField(blank=True, default='Thoughtful, practical guides for every stage of life together—from choosing a breed and welcoming a puppy to everyday health, training and senior care.')
    hero_image = models.ImageField(upload_to='homepage/', blank=True)
    hero_image_alt = models.CharField(max_length=255, blank=True)
    editorial_note = models.TextField(blank=True, default="We aim to make dog ownership easier to navigate with clear explanations, careful sourcing, and a reminder to contact your veterinarian when your dog's health needs individual attention.")
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.hero_image and not self.hero_image_alt.strip():
            raise ValidationError({'hero_image_alt': 'Add descriptive alternative text when a hero image is used.'})

    def delete(self, *args, **kwargs):
        return None

    def __str__(self):
        return 'Homepage settings'


class Author(models.Model):
    name = models.CharField(max_length=160)
    bio = models.TextField(blank=True)
    website = models.URLField(blank=True)
    photo = models.ImageField(upload_to='authors/', blank=True)

    def __str__(self):
        return self.name


class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'
        ARCHIVED = 'archived', 'Archived'
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='articles')
    subcategory = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL, related_name='sub_articles')
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    introduction = models.TextField(blank=True)
    excerpt = models.CharField(max_length=320, blank=True)
    body = models.TextField(blank=True, help_text='Use the formatted editor. Only safe HTML elements are saved.')
    image = models.ImageField(upload_to='articles/', blank=True)
    image_alt = models.CharField(max_length=255, blank=True)
    legacy_image_2 = models.ImageField(upload_to='articles/', blank=True)
    author = models.ForeignKey(Author, null=True, blank=True, on_delete=models.SET_NULL, related_name='articles')
    reviewer = models.ForeignKey(Author, null=True, blank=True, on_delete=models.SET_NULL, related_name='reviewed_articles')
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.DRAFT, db_index=True)
    legacy_import = models.BooleanField(default=False, db_index=True, help_text='Imported from the former publishing system; review before publishing.')
    featured = models.BooleanField(default=False, db_index=True)
    published_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    reading_time = models.PositiveSmallIntegerField(default=1)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)
    og_title = models.CharField(max_length=70, blank=True)
    og_description = models.CharField(max_length=200, blank=True)
    canonical_url = models.URLField(blank=True)
    noindex = models.BooleanField(default=False)
    og_image = models.ImageField(upload_to='social/', blank=True)
    search_intent = models.CharField(max_length=20, blank=True, choices=[('informational','Informational'),('commercial','Commercial'),('transactional','Transactional'),('navigational','Navigational')])
    related_articles = models.ManyToManyField('self', blank=True, symmetrical=False)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ('-published_at', '-created_at')
        indexes = [models.Index(fields=['status','-published_at']), models.Index(fields=['category','status'])]
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.title)[:250]
        if self.status == self.Status.PUBLISHED and not self.published_at: self.published_at = timezone.now()
        try:
            import bleach
            self.body = bleach.clean(self.body, tags=['p','br','h2','h3','h4','strong','b','em','i','ul','ol','li','a','img','figure','figcaption','blockquote','table','thead','tbody','tr','th','td','hr','div'], attributes={'a':['href','title','target','rel'],'img':['src','alt','title','width','height'],'*':['class']}, protocols=['http','https','mailto'], strip=True)
        except ImportError:
            self.body = strip_tags(self.body)
        words = len(strip_tags(self.body).split())
        self.reading_time = max(1, round(words / 220))
        super().save(*args, **kwargs)
    def __str__(self): return self.title
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('description', kwargs={'slug': self.slug})


class ArticleKeyword(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='keywords')
    keyword = models.CharField(max_length=180)
    kind = models.CharField(max_length=12, choices=[('primary','Primary'),('secondary','Secondary'),('longtail','Long-tail')], default='secondary')
    class Meta:
        unique_together = [('article','keyword')]
        ordering = ['kind','keyword']
    def __str__(self): return self.keyword


class ArticleFAQ(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='faqs')
    question = models.CharField(max_length=300)
    answer = models.TextField()
    position = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['position']


class ArticleSource(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='sources')
    title = models.CharField(max_length=255)
    url = models.URLField()
    publisher = models.CharField(max_length=160, blank=True)
    class Meta: ordering = ['id']


class ArticleImage(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='articles/gallery/')
    alt_text = models.CharField(max_length=255)
    caption = models.CharField(max_length=300, blank=True)
    position = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ['position']
