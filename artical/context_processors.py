from django.conf import settings

from .models import Category


def categories(request):
    return {
        'categories': Category.objects.filter(show_in_navigation=True, parent__isnull=True).order_by('name')
    }


def canonical_metadata(request):
    site_url = getattr(settings, 'SITE_URL', '').rstrip('/')
    canonical_url = f"{site_url}{request.path}" if site_url else request.build_absolute_uri(request.path)
    return {'canonical_url': canonical_url}
