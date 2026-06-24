from django import forms
from .models import Teacher


class TeacherForm(forms.ModelForm):
    """Form for creating and editing teachers."""

    class Meta:
        model = Teacher
        fields = [
            'subject', 'full_name', 'profile_image', 'experience',
            'level', 'certificates', 'phone', 'description',
            'rating', 'lesson_price', 'is_active',
        ]
        widgets = {
            'subject': forms.Select(attrs={
                'class': 'form-select',
            }),
            'full_name': forms.TextInput(attrs={
                'placeholder': 'e.g. John Smith',
            }),
            'experience': forms.NumberInput(attrs={
                'min': 0, 'max': 50, 'placeholder': 'Years of experience',
            }),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'certificates': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'IELTS Certificate (Band 8)\nTEFL Certificate\nBachelor in Education',
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': '+1 234 567 8900',
            }),
            'description': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Tell students about your teaching style, experience, and approach...',
            }),
            'rating': forms.NumberInput(attrs={
                'min': 1.0, 'max': 5.0, 'step': 0.1, 'placeholder': '4.5',
            }),
            'lesson_price': forms.NumberInput(attrs={
                'min': 0, 'step': 0.01, 'placeholder': '25.00',
            }),
        }
        labels = {
            'lesson_price': 'Lesson Price ($)',
            'experience': 'Experience (years)',
            'rating': 'Rating (1.0 – 5.0)',
        }
