from django.db import migrations


SUBJECTS = [
    {'name': 'English', 'icon': '🇬🇧', 'color': 'blue', 'order': 1,
     'description': 'Learn English from beginner to advanced level with expert teachers.'},
    {'name': 'Korean', 'icon': '🇰🇷', 'color': 'rose', 'order': 2,
     'description': 'Master Korean language, grammar, and K-culture with native speakers.'},
    {'name': 'Russian', 'icon': '🇷🇺', 'color': 'red', 'order': 3,
     'description': 'Study Russian language and literature with experienced tutors.'},
    {'name': 'Math', 'icon': '📐', 'color': 'indigo', 'order': 4,
     'description': 'From basic arithmetic to calculus and beyond — math made easy.'},
    {'name': 'Physics', 'icon': '⚛️', 'color': 'violet', 'order': 5,
     'description': 'Explore mechanics, thermodynamics, electromagnetism and more.'},
    {'name': 'Chemistry', 'icon': '🧪', 'color': 'emerald', 'order': 6,
     'description': 'Understand chemical reactions, periodic table, and lab techniques.'},
    {'name': 'Biology', 'icon': '🧬', 'color': 'green', 'order': 7,
     'description': 'Discover life sciences: cells, genetics, ecology, and evolution.'},
    {'name': 'History', 'icon': '🏛️', 'color': 'amber', 'order': 8,
     'description': 'Travel through time with engaging world and regional history lessons.'},
    {'name': 'IT', 'icon': '💻', 'color': 'cyan', 'order': 9,
     'description': 'Programming, networking, databases, and software development skills.'},
    {'name': 'Others', 'icon': '🎓', 'color': 'slate', 'order': 10,
     'description': 'Explore more subjects and find the perfect teacher for your needs.'},
]


def seed_subjects(apps, schema_editor):
    Subject = apps.get_model('subjects', 'Subject')
    from django.utils.text import slugify
    for data in SUBJECTS:
        Subject.objects.get_or_create(
            name=data['name'],
            defaults={
                'slug': slugify(data['name']),
                'icon': data['icon'],
                'color': data['color'],
                'order': data['order'],
                'description': data['description'],
                'is_active': True,
            }
        )


def remove_subjects(apps, schema_editor):
    Subject = apps.get_model('subjects', 'Subject')
    Subject.objects.filter(name__in=[s['name'] for s in SUBJECTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('subjects', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_subjects, remove_subjects),
    ]
