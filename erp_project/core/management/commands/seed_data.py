# core/management/commands/seed_data.py

import datetime
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Department, Employee, Project

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Deleting old data...')
        # Clear existing data
        Project.objects.all().delete()
        Employee.objects.all().delete()
        Department.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

        self.stdout.write('Creating new data...')

        # --- Create Users ---
        admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'adminpass')
        manager_user = User.objects.create_user('manager', 'manager@example.com', 'managerpass', first_name='John', last_name='Doe')
        emp1_user = User.objects.create_user('employee1', 'emp1@example.com', 'emppass', first_name='Alice', last_name='Smith')
        emp2_user = User.objects.create_user('employee2', 'emp2@example.com', 'emppass', first_name='Bob', last_name='Johnson')

        # --- Create Departments ---
        hr_dept = Department.objects.create(name='Human Resources', description='Handles all employee-related activities.')
        eng_dept = Department.objects.create(name='Engineering', description='Core software and hardware development.')

        # --- Create Employees ---
        Employee.objects.create(user=admin_user, role='ADMIN', department=hr_dept, salary=150000)
        manager_emp = Employee.objects.create(user=manager_user, role='MANAGER', department=eng_dept, salary=120000)
        emp1 = Employee.objects.create(user=emp1_user, role='EMPLOYEE', department=eng_dept, salary=80000)
        emp2 = Employee.objects.create(user=emp2_user, role='EMPLOYEE', department=hr_dept, salary=75000)

        # --- Create Projects ---
        today = datetime.date.today()
        proj1 = Project.objects.create(
            name='ERP System V2',
            description='Next generation of the internal ERP system.',
            start_date=today - datetime.timedelta(days=30),
            end_date=today + datetime.timedelta(days=150)
        )
        proj1.employees.add(manager_emp, emp1)

        proj2 = Project.objects.create(
            name='Onboarding Automation',
            description='Automate the new hire onboarding process.',
            start_date=today,
            end_date=today + datetime.timedelta(days=90)
        )
        proj2.employees.add(emp2)

        # Old/finished project
        Project.objects.create(
            name='Legacy System Maintenance',
            description='Maintenance work on the old platform.',
            start_date=today - datetime.timedelta(days=365),
            end_date=today - datetime.timedelta(days=30)
        )

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database.'))