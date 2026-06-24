import django.core.validators
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('subjects', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Teacher',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('full_name', models.CharField(max_length=200, verbose_name='Full Name')),
                ('profile_image', models.ImageField(blank=True, null=True, upload_to='teachers/profiles/', verbose_name='Profile Image')),
                ('experience', models.PositiveIntegerField(default=1, help_text='Number of years of teaching experience', verbose_name='Experience (years)')),
                ('level', models.CharField(
                    choices=[('beginner', 'Beginner'), ('intermediate', 'Intermediate'), ('advanced', 'Advanced'), ('expert', 'Expert')],
                    default='beginner',
                    max_length=20,
                    verbose_name='Teaching Level',
                )),
                ('certificates', models.TextField(blank=True, help_text='List certificates and qualifications (one per line)', verbose_name='Certificates')),
                ('phone', models.CharField(max_length=30, verbose_name='Phone Number')),
                ('description', models.TextField(verbose_name='About the Teacher')),
                ('rating', models.DecimalField(
                    decimal_places=1,
                    default=5.0,
                    max_digits=3,
                    validators=[django.core.validators.MinValueValidator(1.0), django.core.validators.MaxValueValidator(5.0)],
                    verbose_name='Rating (1-5)',
                )),
                ('lesson_price', models.DecimalField(
                    decimal_places=2,
                    default=0.0,
                    max_digits=10,
                    validators=[django.core.validators.MinValueValidator(0)],
                    verbose_name='Lesson Price ($)',
                )),
                ('is_active', models.BooleanField(default=True, verbose_name='Active')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('subject', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='teachers',
                    to='subjects.subject',
                    verbose_name='Subject',
                )),
            ],
            options={
                'verbose_name': 'Teacher',
                'verbose_name_plural': 'Teachers',
                'ordering': ['-rating', 'full_name'],
            },
        ),
        migrations.CreateModel(
            name='CertificateFile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Certificate Title')),
                ('file', models.FileField(blank=True, null=True, upload_to='teachers/certificates/', verbose_name='Certificate File')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('teacher', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='certificate_files',
                    to='teachers.teacher',
                )),
            ],
            options={
                'verbose_name': 'Certificate',
                'verbose_name_plural': 'Certificates',
            },
        ),
    ]
