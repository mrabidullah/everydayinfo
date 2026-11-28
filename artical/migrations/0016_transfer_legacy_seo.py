from django.db import migrations

def transfer_seo(apps, schema_editor):
    db = schema_editor.connection.alias
    Category = apps.get_model('artical','Category')
    LegacyCategory = apps.get_model('category_page','Category2')
    OldHome = apps.get_model('artical','HomePage')
    HomeSettings = apps.get_model('artical','DogHomepageSettings')
    for old in LegacyCategory.objects.using(db).iterator():
        category = Category.objects.using(db).filter(slug=old.slug).first() or Category.objects.using(db).filter(name__iexact=old.name).first()
        if category:
            fields = []
            if old.seo_title and not category.seo_title: category.seo_title=old.seo_title; fields.append('seo_title')
            if old.seo_description and not category.seo_description: category.seo_description=old.seo_description[:160]; fields.append('seo_description')
            if fields: category.save(using=db, update_fields=fields)
    legacy_home = OldHome.objects.using(db).first()
    new_home = HomeSettings.objects.using(db).filter(pk=1).first()
    if legacy_home and new_home:
        fields=[]
        if legacy_home.seo_title and not new_home.seo_title: new_home.seo_title=legacy_home.seo_title; fields.append('seo_title')
        if legacy_home.seo_description and not new_home.seo_description: new_home.seo_description=legacy_home.seo_description[:160]; fields.append('seo_description')
        if fields: new_home.save(using=db, update_fields=fields)

class Migration(migrations.Migration):
    dependencies = [
        ('artical','0015_create_dog_homepage_settings'),
        ('category_page','0003_category2_seo_description_category2_seo_title_and_more'),
    ]
    operations = [migrations.RunPython(transfer_seo, migrations.RunPython.noop)]
