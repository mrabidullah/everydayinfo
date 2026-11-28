"""
URL configuration for confi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from category_page.views import category_detail

from artical.views import description_page, home, mx1_description_page, search
from tool.views import tool_page,about_page,trending_page,ed,pr,support,vet_disclaimer,affiliate_disclosure
from confi.sitemaps import (
    CategorySitemap,
    ContentSitemap,
    StaticViewSitemap,
    robots_txt,
)

sitemaps = {
    "static": StaticViewSitemap,
    "categories": CategorySitemap,
    "articles": ContentSitemap,
}

urlpatterns = [
    path('', home, name='home'),
    
    path('admin/', admin.site.urls),
    path('tinymce/', include('tinymce.urls')),
    path('description/<slug:slug>/', description_page, name='description'),
    path('guide/<int:pk>/', mx1_description_page, name='mx1_description'),
    path('search/', search, name='search'),
    path('category/<slug:slug>/', category_detail, name='category'),
    path('tool/', tool_page, name='tool'),
    path('about/', about_page, name='about'),
    path('trending/', trending_page, name='trending'),
    path('ed/',ed,name='ed'),
    path('veterinary-disclaimer/', vet_disclaimer, name='veterinary_disclaimer'),
    path('affiliate-disclosure/', affiliate_disclosure, name='affiliate_disclosure'),
    path('pr/',pr,name='pr'),
    path('sp/',support,name='sp'),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
