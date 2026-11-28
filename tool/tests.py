from django.test import TestCase
from django.urls import reverse
from category_page.models import Category2, MX1_content


class ContentPageTests(TestCase):
	def setUp(self):
		self.tool_item = self.create_content('Tools', 'tools-guide')
		self.trending_item = self.create_content('Trending', 'trending-guide')

	def create_content(self, category_name, title):
		category = Category2.objects.create(name=category_name, slug=category_name)
		return MX1_content.objects.create(
			category=category,
			title=title,
			description='Guide description',
			image='content/guide.jpg',
			h2_1='Section one',
			description_1='First section description',
			h2_2='Section two',
			description_2='Second section description',
			image_2='content/guide-secondary.jpg',
			h2_3='Section three',
			description_3='Third section description',
		)

	def test_tool_and_trending_pages_render(self):
		self.assertEqual(self.client.get('/tool/').status_code, 200)
		self.assertEqual(self.client.get('/trending/').status_code, 200)

	def test_unreviewed_legacy_guide_is_not_public(self):
		from django.core.management import call_command
		call_command('sync_legacy_content', verbosity=0)
		response = self.client.get(reverse('mx1_description', args=[self.trending_item.pk]))
		self.assertEqual(response.status_code, 301)
		self.assertEqual(self.client.get(response['Location']).status_code, 200)
