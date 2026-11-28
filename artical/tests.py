import json
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Article, Category

class PublicSiteTests(TestCase):
    def setUp(self):
        self.category = Category.objects.get(slug='dog-training-behavior')
        self.article = Article.objects.create(category=self.category, title='A helpful dog training guide', slug='helpful-dog-training-guide',
            introduction='Practical training guidance.', excerpt='A short guide.', body='<h2>Start simply</h2><p>Use consistency.</p><script>alert(1)</script>', status='published')

    def test_homepage_is_dog_focused(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Good care starts with understanding your dog.')

    def test_legacy_content_is_preserved_but_quarantined(self):
        from django.core.management import call_command
        from .models import Content
        old = Content.objects.create(category=self.category, title='Legacy lifestyle piece', slug='legacy-lifestyle-piece',
            description='Old copy', image='content/old.jpg', h2_1='One', description_1='One', h2_2='Two', description_2='Two',
            image_2='content/old2.jpg', h2_3='Three', description_3='Three', link='https://example.org')
        call_command('sync_legacy_content', verbosity=0)
        self.assertEqual(self.client.get(f'/description/{old.slug}/').status_code, 200)
        self.assertContains(self.client.get('/'), old.title)
        self.assertTrue(Content.objects.filter(pk=old.pk).exists())

    def test_article_renders_metadata_and_sanitized_body(self):
        response = self.client.get(self.article.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'application/ld+json')
        self.assertNotContains(response, '<script>alert(1)</script>')
        self.assertContains(response, '<h2>Start simply</h2>')

    def test_category_search_robots_and_sitemap(self):
        self.assertEqual(self.client.get(f'/category/{self.category.slug}/').status_code, 200)
        self.assertContains(self.client.get('/search/?q=training'), 'helpful-dog-training-guide')
        self.assertEqual(self.client.get('/robots.txt').status_code, 200)
        sitemap = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap.status_code, 200)
        self.assertContains(sitemap, self.article.get_absolute_url())

    def test_public_pages_and_contact_form(self):
        for path in ('/about/','/ed/','/pr/','/tool/','/trending/','/sp/'):
            self.assertEqual(self.client.get(path).status_code, 200, path)
        response = self.client.post('/sp/', {'name':'Reader','email':'reader@example.com','topic':'Correction','subject':'A correction','message':'Please review this sentence.','consent':'on'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'message has been received')

    def test_admin_article_form_loads_tinymce(self):
        User = get_user_model()
        User.objects.create_superuser(username='editor', email='editor@example.com', password='a-safe-test-password-12345')
        self.client.login(username='editor', password='a-safe-test-password-12345')
        response = self.client.get('/admin/artical/article/add/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'tinymce')
