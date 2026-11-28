from django.db import migrations


def restore_published_legacy_articles(apps, schema_editor):
    Article = apps.get_model("artical", "Article")
    Article.objects.using(schema_editor.connection.alias).filter(
        legacy_import=True
    ).update(status="published", featured=False)


class Migration(migrations.Migration):
    dependencies = [("artical", "0016_transfer_legacy_seo")]
    operations = [migrations.RunPython(restore_published_legacy_articles, migrations.RunPython.noop)]
