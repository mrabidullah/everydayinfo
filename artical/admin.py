from django.contrib import admin
from tinymce.widgets import TinyMCE
from django.core.exceptions import ValidationError
from django.forms.models import BaseInlineFormSet
from django.utils.html import format_html, format_html_join
from .models import (Category, Content, HomePage, DogHomepageSettings, Article, Author, ArticleKeyword, ArticleFAQ, ArticleSource, ArticleImage)

class KeywordInlineFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        count = sum(1 for row in self.forms if not row.errors and row.cleaned_data
                    and not row.cleaned_data.get('DELETE') and row.cleaned_data.get('kind') == 'primary')
        if count > 1:
            raise ValidationError('Each article can have only one primary keyword.')

class KeywordInline(admin.TabularInline):
    model = ArticleKeyword
    extra = 2
    formset = KeywordInlineFormSet

class FAQInline(admin.StackedInline):
    model = ArticleFAQ
    extra = 0

class SourceInline(admin.TabularInline):
    model = ArticleSource
    extra = 0

class ImageInline(admin.TabularInline):
    model = ArticleImage
    extra = 0

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    from django.db import models as django_models
    formfield_overrides = {django_models.TextField: {'widget': TinyMCE(attrs={'cols': 90, 'rows': 32})}}
    readonly_fields = ('editorial_warnings',)
    list_display = ('title','category','status','featured','published_at','seo_status','primary_keyword')
    list_filter = ('status','featured','category','search_intent')
    search_fields = ('title','introduction','body','keywords__keyword')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('related_articles',)
    inlines = [KeywordInline, FAQInline, SourceInline, ImageInline]
    fieldsets = [('Article', {'fields': ('title','slug','category','subcategory','introduction','excerpt','body','image','image_alt','author','reviewer')}),
                 ('Publishing', {'fields': ('status','featured','published_at','related_articles')}),
                 ('Search and sharing', {'fields': ('seo_title','seo_description','search_intent','canonical_url','noindex','og_title','og_description','og_image','editorial_warnings')})]
    def seo_status(self,obj):
        return 'Needs SEO description' if not obj.seo_description else 'SEO description set'
    seo_status.short_description = 'SEO'
    @admin.display(description='Primary keyword')
    def primary_keyword(self,obj):
        keyword = obj.keywords.filter(kind='primary').first()
        return keyword.keyword if keyword else 'Not set'
    @admin.display(description='Editorial checks')
    def editorial_warnings(self,obj):
        if not obj.pk: return 'Save the article before checking its keywords.'
        warnings=[]
        if not obj.seo_title: warnings.append('SEO title is blank (the page title is used).')
        if not obj.seo_description: warnings.append('Meta description is blank.')
        primary = obj.keywords.filter(kind='primary').first()
        if not primary: warnings.append('Choose one primary focus keyword.')
        elif obj.keywords.filter(kind='primary').count()>1: warnings.append('Multiple primary keywords are assigned.')
        if obj.image and not obj.image_alt: warnings.append('Add descriptive alt text to the featured image.')
        if primary:
            overlaps = ArticleKeyword.objects.filter(kind='primary',keyword__iexact=primary.keyword).exclude(article=obj).values_list('article__title',flat=True)[:5]
            names=list(overlaps)
            if names: warnings.append('Primary keyword also used by: '+', '.join(names))
        return format_html_join('', '<div>• {}</div>', ((warning,) for warning in warnings)) if warnings else 'No common editorial gaps found.'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','parent','slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(DogHomepageSettings)
class DogHomepageSettingsAdmin(admin.ModelAdmin):
    fieldsets = [('Hero', {'fields': ('headline','introduction','hero_image','hero_image_alt')}),
                 ('Editorial note', {'fields': ('editorial_note',)}),
                 ('Homepage SEO', {'fields': ('seo_title','seo_description')})]
    def has_add_permission(self, request):
        return not DogHomepageSettings.objects.exists()

# Legacy publishing tables remain available for old data and URL compatibility.
admin.site.register(Content)
