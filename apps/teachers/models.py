from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.subjects.models import Subject


class Teacher(models.Model):
    """A teacher/tutor profile available on the marketplace."""

    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]

    LEVEL_COLORS = {
        'beginner': 'green',
        'intermediate': 'blue',
        'advanced': 'violet',
        'expert': 'amber',
    }

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='teachers',
        verbose_name='Subject',
    )
    full_name = models.CharField(max_length=200, verbose_name='Full Name')
    profile_image = models.ImageField(
        upload_to='teachers/profiles/',
        blank=True,
        null=True,
        verbose_name='Profile Image',
    )
    experience = models.PositiveIntegerField(
        default=1,
        verbose_name='Experience (years)',
        help_text='Number of years of teaching experience',
    )
    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='beginner',
        verbose_name='Teaching Level',
    )
    certificates = models.TextField(
        blank=True,
        verbose_name='Certificates',
        help_text='List certificates and qualifications (one per line)',
    )
    phone = models.CharField(max_length=30, verbose_name='Phone Number')
    description = models.TextField(verbose_name='About the Teacher')
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=5.0,
        validators=[MinValueValidator(1.0), MaxValueValidator(5.0)],
        verbose_name='Rating (1-5)',
    )
    lesson_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        validators=[MinValueValidator(0)],
        verbose_name='Lesson Price ($)',
    )
    is_active = models.BooleanField(default=True, verbose_name='Active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Teacher'
        verbose_name_plural = 'Teachers'
        ordering = ['-rating', 'full_name']

    def __str__(self):
        return f'{self.full_name} — {self.subject.name} ({self.get_level_display()})'

    def get_rating_range(self):
        """Return range for star display."""
        return range(1, 6)

    def get_filled_stars(self):
        return int(self.rating)

    def get_certificates_list(self):
        """Return certificates as a list."""
        if self.certificate_files.exists():
            return list(self.certificate_files.all())
        lines = [c.strip() for c in self.certificates.split('\n') if c.strip()]
        return lines

    @property
    def level_color(self):
        return self.LEVEL_COLORS.get(self.level, 'gray')


class CertificateFile(models.Model):
    """Optional file upload for teacher certificates."""
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='certificate_files',
    )
    title = models.CharField(max_length=200, verbose_name='Certificate Title')
    file = models.FileField(
        upload_to='teachers/certificates/',
        blank=True,
        null=True,
        verbose_name='Certificate File',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Certificate'
        verbose_name_plural = 'Certificates'

    def __str__(self):
        return f'{self.teacher.full_name} — {self.title}'
