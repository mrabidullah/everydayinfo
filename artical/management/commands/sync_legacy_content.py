from django.core.management.base import BaseCommand
from django.utils.html import escape
from django.utils.text import slugify

from artical.models import Article, Category, Content
from category_page.models import MX1_content


def legacy_body(item):
    parts = [f"<p>{escape(item.description or '')}</p>"]
    for heading, paragraph in (
        (item.h2_1, item.description_1),
        (item.h2_2, item.description_2),
        (item.h2_3, item.description_3),
    ):
        if heading:
            parts.append(f"<h2>{escape(heading)}</h2>")
        if paragraph:
            parts.append(f"<p>{escape(paragraph)}</p>")
    return "\n".join(parts)


class Command(BaseCommand):
    help = "Copy legacy Content and MX1_content records into the public Article library."

    def handle(self, *args, **options):
        copied = 0
        for item in Content.objects.select_related("category").iterator():
            category = item.category
            if not category.show_in_navigation:
                category.show_in_navigation = True
                category.save(update_fields=["show_in_navigation"])
            copied += self.copy_article(
                slug=item.slug,
                category=category,
                item=item,
            )

        for item in MX1_content.objects.select_related("category").iterator():
            old_category = item.category
            category, _ = Category.objects.get_or_create(
                slug=old_category.slug[:50] or slugify(old_category.name)[:50] or f"legacy-{old_category.pk}",
                defaults={
                    "name": old_category.name[:100] or "Dog Care",
                    "description": f"Guides and information about {old_category.name or 'dog care'}.",
                    "show_in_navigation": True,
                },
            )
            if not category.show_in_navigation:
                category.show_in_navigation = True
                category.save(update_fields=["show_in_navigation"])
            copied += self.copy_article(
                slug=f"guide-{item.pk}",
                category=category,
                item=item,
            )

        self.stdout.write(self.style.SUCCESS(f"Synced {copied} legacy article(s)."))

    def copy_article(self, *, slug, category, item):
        article, created = Article.objects.get_or_create(
            slug=slug,
            defaults={
                "category": category,
                "title": item.title,
                "introduction": item.description or "",
                "excerpt": (item.description or "")[:320],
                "body": legacy_body(item),
                "image": item.image.name,
                "legacy_image_2": item.image_2.name,
                "legacy_import": True,
                "status": Article.Status.PUBLISHED,
                "published_at": item.created_at,
                "seo_title": item.seo_title or "",
                "seo_description": (item.seo_description or "")[:160],
            },
        )
        if not created and article.legacy_import:
            article.status = Article.Status.PUBLISHED
            article.save(update_fields=["status"])
        return int(created)
