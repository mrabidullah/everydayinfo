import json
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils.html import strip_tags
from .models import Article, Category, DogHomepageSettings
from category_page.models import MX1_content

BRAND = 'Good Dog Guide'

def _json_ld(value):
    return json.dumps(value, ensure_ascii=False).replace('&','\\u0026').replace('<','\\u003c').replace('>','\\u003e')

def _seo_context(request, title, description, image=None, *, noindex=False, canonical=None, og_title=None, og_description=None):
    image_url = ''
    if image:
        try: image_url = request.build_absolute_uri(image.url)
        except (ValueError, AttributeError): pass
    return {'seo_title': title[:70], 'seo_description': strip_tags(description)[:160], 'seo_image': image_url,
            'og_title': og_title or title, 'og_description': og_description or strip_tags(description)[:160],
            'page_robots': 'noindex,follow' if noindex else 'index,follow',
            'canonical_override': canonical or ''}

def home(request):
    articles = Article.objects.filter(status=Article.Status.PUBLISHED).select_related('category','author')
    featured = articles.filter(featured=True)[:3]
    categories = Category.objects.filter(parent__isnull=True, show_in_navigation=True).order_by('name')
    topic_sections = []
    for slug in ('dog-breeds-breed-guides','dog-nutrition-feeding','dog-health-wellness','dog-training-behavior','puppy-care-development','dog-grooming-hygiene'):
        category = categories.filter(slug=slug).first()
        if category:
            picks = category.articles.filter(status=Article.Status.PUBLISHED).select_related('category')[:3]
            if picks:
                topic_sections.append({'category':category,'articles':picks})
    hero = DogHomepageSettings.objects.filter(pk=1).first()
    website_schema = {'@context':'https://schema.org','@type':'WebSite','name':BRAND,'url':request.build_absolute_uri('/'),
        'potentialAction':{'@type':'SearchAction','target':request.build_absolute_uri('/search/')+'?q={search_term_string}','query-input':'required name=search_term_string'}}
    hero = hero or DogHomepageSettings(headline='Good care starts with understanding your dog.', introduction='Thoughtful, practical guides for every stage of life together—from choosing a breed and welcoming a puppy to everyday health, training and senior care.', editorial_note="We aim to make dog ownership easier to navigate with clear explanations, careful sourcing, and a reminder to contact your veterinarian when your dog's health needs individual attention.")
    return render(request, 'index.html', {'featured_articles': featured, 'latest_articles': articles[:8], 'dog_categories': categories, 'topic_sections':topic_sections,
        'homepage_settings':hero,'website_schema':_json_ld(website_schema),
        **_seo_context(request, (hero.seo_title if hero and hero.seo_title else f'{BRAND} | Practical, Responsible Dog Care'),
        hero.seo_description if hero and hero.seo_description else 'Clear, practical guides for dog owners—from choosing a breed to everyday care.')})

def description_page(request, slug):
    article = Article.objects.filter(slug=slug, status=Article.Status.PUBLISHED).select_related('category','author','reviewer').prefetch_related('faqs','sources','images','related_articles__category').first()
    if article:
        intro = article.introduction or article.excerpt or ''
        meta_title = article.seo_title or f'{article.title} | {BRAND}'
        meta_desc = article.seo_description or intro or article.title
        article_schema = {'@type':'Article','headline':article.title,'description':strip_tags(meta_desc),
                  'mainEntityOfPage':request.build_absolute_uri(article.get_absolute_url()),'dateModified':article.updated_at.isoformat(),
                  'articleSection':article.category.name,'publisher':{'@type':'Organization','name':BRAND}}
        if article.published_at: article_schema['datePublished'] = article.published_at.isoformat()
        if article.author: article_schema['author'] = {'@type':'Person','name':article.author.name}
        if article.image: article_schema['image'] = request.build_absolute_uri(article.image.url)
        schema = {'@context':'https://schema.org','@graph':[article_schema,{'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':1,'name':'Home','item':request.build_absolute_uri('/')},
            {'@type':'ListItem','position':2,'name':article.category.name,'item':request.build_absolute_uri(f'/category/{article.category.slug}/')},
            {'@type':'ListItem','position':3,'name':article.title,'item':request.build_absolute_uri(article.get_absolute_url())}]}]}
        return render(request,'description_page.html',{'article':article,'article_schema':_json_ld(schema),
            **_seo_context(request,meta_title,meta_desc,article.og_image or article.image, noindex=article.noindex,canonical=article.canonical_url,
                og_title=article.og_title or meta_title,og_description=article.og_description or meta_desc)})
    # Unreviewed legacy articles stay in the CMS but are not served or indexed.
    raise Http404

def mx1_description_page(request, pk):
    old = get_object_or_404(MX1_content, pk=pk)
    article = Article.objects.filter(slug=f'guide-{old.pk}', status=Article.Status.PUBLISHED).first()
    if article:
        from django.shortcuts import redirect
        return redirect(article.get_absolute_url(), permanent=True)
    raise Http404

def search(request):
    query = request.GET.get('q','').strip()
    results = Article.objects.none()
    if query:
        results = Article.objects.filter(status=Article.Status.PUBLISHED).filter(Q(title__icontains=query)|Q(introduction__icontains=query)|Q(excerpt__icontains=query)|Q(body__icontains=query)|Q(category__name__icontains=query)|Q(keywords__keyword__icontains=query)).select_related('category').distinct()
    page = Paginator(results, 12).get_page(request.GET.get('page'))
    return render(request,'search_results.html',{'query':query,'page_obj':page,'articles':page.object_list,
        **_seo_context(request,f'Search{(": "+query) if query else " dog care guides"}',f'Search {BRAND} dog care articles.',noindex=True)})
