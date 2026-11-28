from django.db import migrations

def create_settings(apps, schema_editor):
    Settings = apps.get_model('artical', 'DogHomepageSettings')
    Settings.objects.using(schema_editor.connection.alias).get_or_create(pk=1)

class Migration(migrations.Migration):
    dependencies = [('artical','0014_quarantine_legacy_articles')]
    operations = [migrations.RunPython(create_settings, migrations.RunPython.noop)]
