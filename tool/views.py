from django.shortcuts import render
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import ContactMessage
from artical.views import _seo_context
from artical.models import Article
# Create your views here.


def tool_page(request):
    return render(request, 'tool_page.html', _seo_context(request, 'Dog Care Tools | Good Dog Guide', 'Practical dog care tools are being prepared.'))


def about_page(request):
    return render(request, 'about_page.html', _seo_context(
        request, 'About Good Dog Guide',
        'Learn about Good Dog Guide and our approach to responsible dog care information.',
    ))

def trending_page(request):
    articles = Article.objects.filter(status=Article.Status.PUBLISHED, featured=True).select_related('category')[:30]
    return render(request, 'trending_page.html', {'articles': articles, **_seo_context(request, 'Featured Dog Care Guides | Good Dog Guide', 'Explore selected dog care guides.')})




def pr(request):
    return render(request,'static_pages/pr.html', _seo_context(
        request, 'Privacy Policy | Good Dog Guide',
        'Read how Good Dog Guide handles personal information.',
    ))


def ed(request):
    return render(request,'static_pages/ed.html', _seo_context(
        request, 'Editorial Policy | Good Dog Guide',
        'Learn how Good Dog Guide researches, reviews, and updates dog care articles.',
    ))

def vet_disclaimer(request):
    return render(request, 'static_pages/veterinary_disclaimer.html', _seo_context(
        request, 'Veterinary Disclaimer | Good Dog Guide',
        'Understand the limits of general dog health and care information on Good Dog Guide.',
    ))

def affiliate_disclosure(request):
    return render(request, 'static_pages/affiliate_disclosure.html', _seo_context(
        request, 'Affiliate Disclosure | Good Dog Guide',
        'How Good Dog Guide will identify affiliate links and commercial relationships.',
    ))

def support(request):
    if request.method == 'POST':
        required = ('name','email','topic','subject','message')
        values = {key: request.POST.get(key,'').strip() for key in required}
        try:
            validate_email(values['email'])
        except ValidationError:
            values['email'] = ''
        if all(values.values()) and request.POST.get('consent') == 'on':
            ContactMessage.objects.create(full_name=values['name'][:100], email=values['email'], topic=values['topic'][:100], subject=values['subject'][:200], message=values['message'], consent=True)
            return render(request, 'static_pages/contact_sp.html', {'sent':True, **_seo_context(request, 'Contact Good Dog Guide', 'Contact the editors with a correction or feedback.')})
    return render(request, 'static_pages/contact_sp.html', _seo_context(
        request, 'Contact Good Dog Guide',
        'Contact Good Dog Guide with questions, corrections, or feedback.',
    ))
