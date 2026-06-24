from django.db import models
from django.utils.text import slugify


class Subject(models.Model):
    """A subject/discipline available for tutoring."""

    name = models.CharField(max_length=100, unique=True, verbose_name='Subject Name')
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name='Slug')
    icon = models.CharField(
        max_length=10,
        default='📚',
        verbose_name='Icon (emoji)',
        help_text='Use an emoji to represent this subject',
    )
    description = models.TextField(blank=True, verbose_name='Description')
    color = models.CharField(
        max_length=20,
        default='indigo',
        verbose_name='Color Theme',
        help_text='Tailwind color name (e.g. indigo, emerald, rose)',
    )
    order = models.PositiveIntegerField(default=0, verbose_name='Display Order')
    is_active = models.BooleanField(default=True, verbose_name='Active')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Subject'
        verbose_name_plural = 'Subjects'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_teacher_count(self):
        return self.teachers.filter(is_active=True).count()
