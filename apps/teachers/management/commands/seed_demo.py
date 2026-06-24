"""
Management command to seed demo teachers and create a superuser.

Usage:
    py manage.py seed_demo
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.subjects.models import Subject
from apps.teachers.models import Teacher

User = get_user_model()

DEMO_TEACHERS = [
    {
        'subject_name': 'English',
        'full_name': 'Sarah Johnson',
        'experience': 8,
        'level': 'expert',
        'phone': '+1 555 100 2001',
        'description': 'I am a certified English teacher with 8 years of experience teaching students of all ages. I specialize in conversational English, IELTS preparation, and business communication. My lessons are engaging, practical, and tailored to each student\'s goals.',
        'certificates': 'CELTA Certificate\nIELTS Examiner Certification\nBachelor of Arts in English Literature',
        'rating': 4.9,
        'lesson_price': 35.00,
    },
    {
        'subject_name': 'Korean',
        'full_name': 'Park Jisoo',
        'experience': 5,
        'level': 'advanced',
        'phone': '+82 10 1234 5678',
        'description': 'Native Korean speaker with a passion for teaching Korean culture and language. I cover TOPIK preparation, K-drama Korean, and business Korean for professionals. My students achieve rapid progress through immersive methods.',
        'certificates': 'TOPIK Instructor Certificate\nKorean Language Teaching License\nBachelor in Korean Language Education',
        'rating': 4.8,
        'lesson_price': 30.00,
    },
    {
        'subject_name': 'Math',
        'full_name': 'Michael Chen',
        'experience': 12,
        'level': 'expert',
        'phone': '+1 555 200 3003',
        'description': 'PhD candidate in Mathematics with 12 years of tutoring experience. I teach everything from middle school algebra to university-level calculus and linear algebra. I break complex concepts into simple, understandable pieces.',
        'certificates': 'MSc in Mathematics (MIT)\nPhD Candidate in Applied Mathematics\nSAT/ACT Math Coaching Certification',
        'rating': 5.0,
        'lesson_price': 45.00,
    },
    {
        'subject_name': 'Physics',
        'full_name': 'Dr. Elena Petrova',
        'experience': 15,
        'level': 'expert',
        'phone': '+7 495 123 4567',
        'description': 'Former university physics professor now offering private tutoring. I specialize in classical mechanics, electromagnetism, quantum physics, and exam preparation for physics olympiads.',
        'certificates': 'PhD in Theoretical Physics\nFormer Associate Professor — Moscow State University\nOlympiad Physics Coach',
        'rating': 4.9,
        'lesson_price': 50.00,
    },
    {
        'subject_name': 'IT',
        'full_name': 'Alex Rivera',
        'experience': 6,
        'level': 'advanced',
        'phone': '+1 555 300 4004',
        'description': 'Full-stack developer and coding instructor. I teach Python, JavaScript, web development, databases, and algorithms. From beginners to intermediate developers, I help students land their first tech job or level up their career.',
        'certificates': 'AWS Certified Developer\nGoogle Professional Cloud Developer\nBachelor in Computer Science',
        'rating': 4.7,
        'lesson_price': 40.00,
    },
    {
        'subject_name': 'Russian',
        'full_name': 'Natalia Volkova',
        'experience': 10,
        'level': 'expert',
        'phone': '+7 800 555 3535',
        'description': 'Native Russian speaker with a degree in Linguistics. I teach Russian for all levels — from the alphabet to advanced literature and business Russian. My lessons focus on real-world communication and grammar mastery.',
        'certificates': 'Diploma in Russian Philology\nRFL Teacher Certificate (Russian as Foreign Language)\nDELE Russian Examiner',
        'rating': 4.8,
        'lesson_price': 28.00,
    },
    {
        'subject_name': 'Chemistry',
        'full_name': 'Dr. Omar Hassan',
        'experience': 9,
        'level': 'expert',
        'phone': '+20 100 234 5678',
        'description': 'Chemistry PhD with strong experience teaching high school and university chemistry. I cover organic, inorganic, analytical, and physical chemistry. My students consistently perform in the top percentile on their exams.',
        'certificates': 'PhD in Organic Chemistry\nACS Certified Chemistry Educator\nIB Chemistry Teacher Certificate',
        'rating': 4.6,
        'lesson_price': 38.00,
    },
    {
        'subject_name': 'Biology',
        'full_name': 'Dr. Aisha Patel',
        'experience': 7,
        'level': 'advanced',
        'phone': '+44 7700 900 123',
        'description': 'Biomedical researcher and tutor specializing in cell biology, genetics, ecology, and human anatomy. I make complex biological concepts accessible and engaging for both high school and university students.',
        'certificates': 'MSc Biomedical Science (Imperial College London)\nA-Level Biology Examiner\nOCR Biology Specialist Endorsement',
        'rating': 4.7,
        'lesson_price': 32.00,
    },
    {
        'subject_name': 'History',
        'full_name': 'James O\'Brien',
        'experience': 14,
        'level': 'expert',
        'phone': '+1 555 400 5005',
        'description': 'History graduate and passionate educator covering world history, European history, American history, and historiography. I use primary sources and storytelling to bring the past alive for my students.',
        'certificates': 'MA in World History (Oxford)\nAP History Teacher Certification\nNational Geographic Certified Educator',
        'rating': 4.8,
        'lesson_price': 30.00,
    },
    {
        'subject_name': 'Math',
        'full_name': 'Sofia Mendes',
        'experience': 3,
        'level': 'intermediate',
        'phone': '+55 11 9 8765 4321',
        'description': 'Recent mathematics graduate specializing in teaching middle and high school students. I focus on building a strong foundation in algebra, geometry, and statistics using visual methods and real-world examples.',
        'certificates': 'BSc in Mathematics Education\nCambrige Maths Teacher Training',
        'rating': 4.4,
        'lesson_price': 20.00,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with demo teachers and a superuser admin'

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING('🌱 Seeding demo data...'))

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@teacheracademy.com',
                password='admin123',
                role='admin',
                first_name='Admin',
                last_name='User',
            )
            self.stdout.write(self.style.SUCCESS('✅ Superuser created: admin / admin123'))
        else:
            self.stdout.write(self.style.WARNING('⚠️  Superuser "admin" already exists'))

        # Seed teachers
        created = 0
        skipped = 0
        for data in DEMO_TEACHERS:
            try:
                subject = Subject.objects.get(name=data['subject_name'])
            except Subject.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'Subject "{data["subject_name"]}" not found. Run migrations first.'))
                continue

            teacher, was_created = Teacher.objects.get_or_create(
                full_name=data['full_name'],
                defaults={
                    'subject': subject,
                    'experience': data['experience'],
                    'level': data['level'],
                    'phone': data['phone'],
                    'description': data['description'],
                    'certificates': data['certificates'],
                    'rating': data['rating'],
                    'lesson_price': data['lesson_price'],
                    'is_active': True,
                }
            )
            if was_created:
                created += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(f'✅ Teachers created: {created}, skipped: {skipped}'))
        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('🎉 Demo data seeded successfully!'))
        self.stdout.write('')
        self.stdout.write('   Admin login: http://127.0.0.1:8000/admin/')
        self.stdout.write('   Username: admin')
        self.stdout.write('   Password: admin123')
        self.stdout.write('')
