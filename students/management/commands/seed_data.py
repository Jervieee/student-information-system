from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from students.models import Student, Teacher


class Command(BaseCommand):
    help = 'Seed initial accounts, students, and teachers if database is empty.'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='Admin12345!',
                first_name='Admin',
                last_name='User',
            )
            self.stdout.write(self.style.SUCCESS('Created default admin user.'))

        if not User.objects.filter(username='student_user').exists():
            User.objects.create_user(
                username='student_user',
                email='chelsea.user@example.com',
                password='Student123!',
                first_name='Chelsea',
                last_name='Mendoza',
            )
            self.stdout.write(self.style.SUCCESS('Created default regular user.'))

        if Student.objects.count() == 0:
            initial_students = [
                ('22-SN-0001', 'Juan Dela Cruz', 21, 'BSIT', 'juan.delacruz@example.com', 3),
                ('22-SN-0002', 'Maria Santos', 20, 'BSCS', 'maria.santos@example.com', 2),
                ('22-SN-0003', 'Pedro Reyes', 22, 'BSIT', 'pedro.reyes@example.com', 4),
                ('22-SN-0004', 'Chelsea Mendoza', 21, 'BSIT', 'chelsea.mendoza@example.com', 4),
                ('22-SN-0005', 'Jherve Villanueva', 22, 'BSIT', 'jherve.villanueva@example.com', 4),
                ('22-SN-0006', 'Mark Bautista', 21, 'BSCS', 'mark.bautista@example.com', 3),
                ('22-SN-0007', 'Marianne Aquino', 20, 'BSIT', 'marianne.aquino@example.com', 4),
                ('22-SN-0008', 'Sophia Ramos', 21, 'BSIS', 'sophia.ramos@example.com', 2),
                ('22-SN-0009', 'Daniel Torres', 22, 'BSCS', 'daniel.torres@example.com', 3),
                ('22-SN-0010', 'Camille Garcia', 20, 'BSIT', 'camille.garcia@example.com', 1),
                ('22-SN-0011', 'Liam Navarro', 21, 'BSIT', 'liam.navarro@example.com', 3),
                ('22-SN-0012', 'Chloe Fernandez', 20, 'BSIS', 'chloe.fernandez@example.com', 2),
            ]
            Student.objects.bulk_create(
                [
                    Student(
                        student_id=sid,
                        name=name,
                        age=age,
                        course=course,
                        email=email,
                        year_level=yr,
                    )
                    for sid, name, age, course, email, yr in initial_students
                ]
            )
            self.stdout.write(self.style.SUCCESS('Seeded 12 students.'))

        if Teacher.objects.count() == 0:
            initial_teachers = [
                ('22-TC-0001', 'Napoleon Camus Hermoso', 35, 'BSIT', 'Elective 4 - Web & Mobile 2', 'napoleon.hermoso@example.com'),
                ('22-TC-0002', 'Elena Cruz', 38, 'BSCS', 'Data Structures & Algorithms', 'elena.cruz@example.com'),
                ('22-TC-0003', 'Roberto Mendoza', 41, 'BSIT', 'Information Assurance & Security', 'roberto.mendoza@example.com'),
                ('22-TC-0004', 'Clarissa Reyes', 33, 'BSIS', 'Systems Integration & Architecture', 'clarissa.reyes@example.com'),
                ('22-TC-0005', 'Marco Villanueva', 36, 'BSIT', 'Operating Systems', 'marco.villanueva@example.com'),
                ('22-TC-0006', 'Patricia Aquino', 31, 'BSCS', 'Software Engineering', 'patricia.aquino@example.com'),
                ('22-TC-0007', 'Rafael Bautista', 44, 'BSIT', 'Database Management Systems', 'rafael.bautista@example.com'),
                ('22-TC-0008', 'Vanessa Santos', 29, 'BSIS', 'Enterprise Architecture', 'vanessa.santos@example.com'),
                ('22-TC-0009', 'Gabriel Torres', 39, 'BSCS', 'Machine Learning Fundamentals', 'gabriel.torres@example.com'),
                ('22-TC-0010', 'Angela Ramos', 34, 'BSIT', 'Mobile Application Development', 'angela.ramos@example.com'),
                ('22-TC-0011', 'Dennis Garcia', 42, 'BSIS', 'IT Project Management', 'dennis.garcia@example.com'),
            ]
            Teacher.objects.bulk_create(
                [
                    Teacher(
                        teacher_id=tid,
                        name=name,
                        age=age,
                        department=dept,
                        subject=subj,
                        email=email,
                    )
                    for tid, name, age, dept, subj, email in initial_teachers
                ]
            )
            self.stdout.write(self.style.SUCCESS('Seeded 11 teachers.'))
