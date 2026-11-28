from django.db import migrations, models
from django.utils.text import slugify


def populate_content_slugs(apps, schema_editor):
    Content = apps.get_model("artical", "Content")
    database = schema_editor.connection.alias
    used_slugs = set()

    for content in Content.objects.using(database).order_by("pk"):
        base_slug = slugify(content.title)[:255] or f"content-{content.pk}"
        candidate = base_slug
        suffix = 2
        while candidate in used_slugs:
            suffix_text = f"-{suffix}"
            candidate = f"{base_slug[:255 - len(suffix_text)]}{suffix_text}"
            suffix += 1
        content.slug = candidate
        content.save(update_fields=["slug"])
        used_slugs.add(candidate)


class Migration(migrations.Migration):

    dependencies = [
        ("artical", "0002_homepage"),
    ]

    operations = [
        migrations.AddField(
            model_name="content",
            name="slug",
            field=models.SlugField(blank=True, max_length=255, null=True),
        ),
        migrations.RunPython(populate_content_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="content",
            name="slug",
            field=models.SlugField(blank=True, max_length=255, unique=True),
        ),
    ]