from django.db import migrations
from django.utils.text import slugify

TOPICS = [
 ('Dog Breeds & Breed Guides','Explore breed traits, care needs and household fit.'),
 ('Dog Nutrition & Feeding','Understand feeding routines, food labels and safe food choices.'),
 ('Dog Health & Wellness','Learn about preventive care and signs that need veterinary attention.'),
 ('Dog Training & Behavior','Find practical, humane training and behavior guidance.'),
 ('Puppy Care & Development','Guidance for preparing for, raising and socializing a puppy.'),
 ('Dog Grooming & Hygiene','Everyday coat, nail, ear and dental care information.'),
 ('Dog Care & Daily Routines','Practical routines for exercise, enrichment and daily wellbeing.'),
 ('Senior Dog Care','Support comfort, mobility and changing needs as dogs age.'),
 ('Dog Safety & First Aid','Learn to recognize hazards and when urgent veterinary help is needed.'),
 ('Dog Products & Buying Guides','Choose useful dog products with clear, responsible buying advice.'),
]

def seed(apps, schema_editor):
    Category = apps.get_model('artical','Category')
    db = schema_editor.connection.alias
    for name, description in TOPICS:
        slug = slugify(name)
        obj, _ = Category.objects.using(db).get_or_create(slug=slug, defaults={'name':name,'description':description,'show_in_navigation':True})
        if not obj.show_in_navigation:
            obj.show_in_navigation = True
            obj.description = obj.description or description
            obj.save(using=db, update_fields=['show_in_navigation','description'])

class Migration(migrations.Migration):
    dependencies = [('artical','0008_category_show_in_navigation')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
