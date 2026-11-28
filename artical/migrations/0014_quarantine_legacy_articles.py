from django.db import migrations

def quarantine(apps, schema_editor):
    db = schema_editor.connection.alias
    Article = apps.get_model('artical', 'Article')
    OldArticle = apps.get_model('artical', 'Content')
    OldGuide = apps.get_model('category_page', 'MX1_content')
    for slug in OldArticle.objects.using(db).values_list('slug', flat=True).iterator():
        Article.objects.using(db).filter(slug=slug).update(status='draft', legacy_import=True, featured=False)
    for pk in OldGuide.objects.using(db).values_list('pk', flat=True).iterator():
        Article.objects.using(db).filter(slug=f'guide-{pk}').update(status='draft', legacy_import=True, featured=False)

class Migration(migrations.Migration):
    dependencies = [
        ('artical', '0013_doghomepagesettings_article_legacy_import'),
        ('category_page', '0003_category2_seo_description_category2_seo_title_and_more'),
    ]
    operations = [migrations.RunPython(quarantine, migrations.RunPython.noop)]
