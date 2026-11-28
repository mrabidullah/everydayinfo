from django.db import migrations
from django.utils.text import slugify
from django.utils.html import escape

def import_content(apps, schema_editor):
    db = schema_editor.connection.alias
    Category = apps.get_model('artical', 'Category')
    Article = apps.get_model('artical', 'Article')
    Legacy = apps.get_model('artical', 'Content')
    OldCategory = apps.get_model('category_page', 'Category2')
    OldGuide = apps.get_model('category_page', 'MX1_content')
    def category_for(name, old_slug='', seo_title='', seo_description=''):
        slug = old_slug or slugify(name) or 'dog-care'
        obj = Category.objects.using(db).filter(slug=slug).first()
        if not obj:
            obj = Category.objects.using(db).filter(name__iexact=name).first()
        if not obj:
            obj = Category.objects.using(db).create(name=name, slug=slug[:50], description=f'Guides and practical information about {name.lower()} for dog owners.', seo_title=seo_title or '', seo_description=(seo_description or '')[:160])
        else:
            update = []
            if seo_title and not obj.seo_title: obj.seo_title = seo_title; update.append('seo_title')
            if seo_description and not obj.seo_description: obj.seo_description = seo_description[:160]; update.append('seo_description')
            if update: obj.save(using=db, update_fields=update)
        return obj
    def body(item):
        result = [f'<p>{escape(item.description or "")}</p>']
        for h, p in ((item.h2_1,item.description_1),(item.h2_2,item.description_2),(item.h2_3,item.description_3)):
            if h: result.append(f'<h2>{escape(h)}</h2>')
            if p: result.append(f'<p>{escape(p)}</p>')
        return '\n'.join(result)
    for item in Legacy.objects.using(db).all().iterator():
        if not Article.objects.using(db).filter(slug=item.slug).exists():
            Article.objects.using(db).create(category_id=item.category_id, title=item.title, slug=item.slug,
                introduction=item.description or '', excerpt=(item.description or '')[:320], body=body(item),
                image=item.image.name, legacy_image_2=item.image_2.name, status='published',
                published_at=item.created_at, seo_title=item.seo_title, seo_description=(item.seo_description or '')[:160])
    categories = {c.pk: category_for(c.name, c.slug, c.seo_title, c.seo_description) for c in OldCategory.objects.using(db).all()}
    for item in OldGuide.objects.using(db).all().iterator():
        slug = f'guide-{item.pk}'
        if not Article.objects.using(db).filter(slug=slug).exists():
            Article.objects.using(db).create(category=categories[item.category_id], title=item.title, slug=slug,
                introduction=item.description or '', excerpt=(item.description or '')[:320], body=body(item),
                image=item.image.name, legacy_image_2=item.image_2.name, status='published',
                published_at=item.created_at, seo_title=item.seo_title, seo_description=(item.seo_description or '')[:160])

class Migration(migrations.Migration):
    dependencies = [('artical','0006_author_category_description_category_parent_article_and_more'), ('category_page','0003_category2_seo_description_category2_seo_title_and_more')]
    operations = [migrations.RunPython(import_content, migrations.RunPython.noop)]
