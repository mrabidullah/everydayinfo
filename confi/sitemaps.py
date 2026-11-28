from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.http import HttpResponse
from django.urls import reverse

from artical.models import Category, Article


class StaticViewSitemap(Sitemap):
    """Public pages that do not have a corresponding database model."""

    priority = 0.7
    changefreq = "weekly"

    def items(self):
        return [
            "home",
            "tool",
            "about",
            "trending",
            "ed",
            "veterinary_disclaimer",
            "affiliate_disclosure",
            "pr",
            "sp",
        ]

    def location(self, item):
        return reverse(item)


class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Category.objects.filter(parent__isnull=True, show_in_navigation=True).order_by("slug")

    def location(self, item):
        return reverse("category", kwargs={"slug": item.slug})


class ContentSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Article.objects.filter(status=Article.Status.PUBLISHED).select_related("category").order_by("slug")

    def location(self, item):
        return reverse("description", kwargs={"slug": item.slug})


def robots_txt(request):
    sitemap_path = reverse("sitemap")
    site_url = getattr(settings, "SITE_URL", "").rstrip("/")
    sitemap_url = (
        f"{site_url}{sitemap_path}"
        if site_url
        else request.build_absolute_uri(sitemap_path)
    )
    return HttpResponse(
        f"User-agent: *\nDisallow: /admin/\nDisallow: /search/\nSitemap: {sitemap_url}\n",
        content_type="text/plain",
    )
