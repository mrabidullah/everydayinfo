from django.contrib import admin

from .models import Category2,MX1_content

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    fields = ('name', 'slug', 'seo_title', 'seo_description')
    
    
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('title', 'description', 'h2_1', 'description_1', 'h2_2', 'description_2', 'h2_3', 'description_3','link','p')
    fields = (
        'category', 'title', 'description', 'image',
        'h2_1', 'description_1', 'h2_2', 'description_2', 'image_2',
        'h2_3', 'description_3', 'link', 'p', 'seo_title', 'seo_description',
    )


admin.site.register(Category2, CategoryAdmin)
admin.site.register(MX1_content, ContentAdmin)


