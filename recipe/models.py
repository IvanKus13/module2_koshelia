from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=255
    )

    def __str__(self):
        return self.name


class Recipe(models.Model):
    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='categories'
    )

    def __str__(self):
        return self.title