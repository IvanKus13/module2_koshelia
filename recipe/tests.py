from django.test import TestCase
from django.urls import reverse

from .models import Recipe, Category


class RecipeViewsTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name='Desserts'
        )

        for index in range(6):
            Recipe.objects.create(
                title=f'Recipe {index}',
                description='Test description',
                category=self.category
            )

    def test_main_view_status_code(self):
        response = self.client.get(
            reverse('main')
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_main_view_template(self):
        response = self.client.get(
            reverse('main')
        )

        self.assertTemplateUsed(
            response,
            'main.html'
        )

    def test_main_view_returns_only_five_recipes(self):
        response = self.client.get(
            reverse('main')
        )

        self.assertEqual(
            len(response.context['recipes']),
            5
        )

    def test_category_list_status_code(self):
        response = self.client.get(
            reverse('category_list')
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_category_list_template(self):
        response = self.client.get(
            reverse('category_list')
        )

        self.assertTemplateUsed(
            response,
            'category_list.html'
        )

    def test_category_contains_recipe_count(self):
        response = self.client.get(
            reverse('category_list')
        )

        category = response.context['categories'][0]

        self.assertEqual(
            category.recipe_count,
            6
        )