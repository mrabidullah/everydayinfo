from django.shortcuts import get_object_or_404, render
from django.core.paginator import Paginator
from artical.models import Category, Article
from artical.views import _seo_context, _json_ld
import json

# Create your views here.



def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, show_in_navigation=True)
    articles = category.articles.filter(status=Article.Status.PUBLISHED).select_related('category')
    page_obj = Paginator(articles, 12).get_page(request.GET.get('page'))
    page_url = request.build_absolute_uri(request.path)
    category_schema = {'@context':'https://schema.org','@graph':[
        {'@type':'CollectionPage','name':category.name,'description':category.description or f'Browse dog care guides about {category.name}.','url':page_url},
        {'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':1,'name':'Home','item':request.build_absolute_uri('/')},
            {'@type':'ListItem','position':2,'name':category.name,'item':page_url}]}]}
    return render(request, 'category/category_page.html', {
        'category': category,
        'page_obj': page_obj,
        'category_schema':_json_ld(category_schema),
        **_seo_context(
            request,
            category.seo_title or f'{category.name} Guides | Good Dog Guide',
            category.seo_description or (category.description or f'Browse practical {category.name} dog care guides.'),
            page_obj.object_list.first().image if page_obj.object_list else None,
            og_title=category.og_title or category.seo_title or f'{category.name} Guides | Good Dog Guide',
            og_description=category.og_description or category.seo_description or category.description,
        ),
    })


