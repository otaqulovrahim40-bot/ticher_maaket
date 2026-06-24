from django.contrib import admin
from .models import Teacher, CertificateFile


class CertificateFileInline(admin.TabularInline):
    model = CertificateFile
    extra = 1
    fields = ('title', 'file')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'full_name', 'subject', 'level', 'experience',
        'rating', 'lesson_price', 'is_active',
    )
    list_filter = ('subject', 'level', 'is_active')
    list_editable = ('is_active', 'rating', 'lesson_price')
    search_fields = ('full_name', 'phone', 'description')
    ordering = ('-rating', 'full_name')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [CertificateFileInline]

    fieldsets = (
        ('Basic Info', {
            'fields': ('subject', 'full_name', 'profile_image', 'phone', 'is_active'),
        }),
        ('Teaching Info', {
            'fields': ('level', 'experience', 'certificates', 'description'),
        }),
        ('Pricing & Rating', {
            'fields': ('lesson_price', 'rating'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )


@admin.register(CertificateFile)
class CertificateFileAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'title', 'created_at')
    search_fields = ('teacher__full_name', 'title')
