from django.contrib import admin
from .models import Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'color', 'order', 'is_active', 'get_teacher_count')
    list_editable = ('order', 'is_active', 'color')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('order', 'name')

    def get_teacher_count(self, obj):
        return obj.get_teacher_count()
    get_teacher_count.short_description = 'Teachers'
