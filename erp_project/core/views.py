# core/views.py

import csv
from django.utils import timezone
from django.http import HttpResponse
from django.db.models import Sum, Count
from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser as IsAdminRole, IsAuthenticated
from .models import Department, Employee, Project
from .serializers import DepartmentSerializer, EmployeeSerializer, ProjectSerializer
from .permissions import IsAdminOrManager, IsAdminUser
from .serializers import UserCreateSerializer # Import the new serializer
from django.contrib.auth.models import User 
# --- CRUD ViewSets ---

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAdminUser] # Only Admins can manage departments

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAdminOrManager] # Admins or Managers can manage employees
    filterset_fields = ['department', 'role']
    search_fields = ['user__username', 'user__first_name', 'user__last_name']

    def get_queryset(self):
        user = self.request.user
        if user.employee.role == 'ADMIN':
            return Employee.objects.all()
        elif user.employee.role == 'MANAGER':
            # Managers can see all employees in their department
            return Employee.objects.filter(department=user.employee.department)
        # Regular employees cannot access this viewset
        return Employee.objects.none()

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminOrManager]
    filterset_fields = ['employees__department', 'start_date', 'end_date']
    search_fields = ['name', 'description']

    def get_queryset(self):
        user = self.request.user
        if user.employee.role in ['ADMIN', 'MANAGER']:
            return Project.objects.all()
        # Employees can only see projects they are assigned to
        return user.employee.projects.all()


# --- Reporting Endpoints ---

class ReportViewSet(viewsets.ViewSet):
    """
    A simple ViewSet for reporting actions.
    """
    permission_classes = [IsAdminOrManager]

    @action(detail=False, methods=['get'], url_path='employees-by-department')
    def employees_by_department(self, request):
        """
        Report: List of employees grouped by department.
        """
        data = Department.objects.annotate(employee_count=Count('employees')).values('name', 'employee_count')
        return Response(data)

    @action(detail=False, methods=['get'], url_path='salary-cost-per-department')
    def salary_cost_per_department(self, request):
        """
        Report: Total salary cost for each department.
        """
        data = Department.objects.annotate(total_salary=Sum('employees__salary')).values('name', 'total_salary')
        return Response(data)

    @action(detail=False, methods=['get'], url_path='active-projects')
    def active_projects(self, request):
        """
        Report: List all active projects.
        """
        today = timezone.now().date()
        active_projects = Project.objects.filter(start_date__lte=today, end_date__gte=today)
        serializer = ProjectSerializer(active_projects, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='export-active-projects-csv')
    def export_active_projects_csv(self, request):
        """
        Bonus: Export the active projects list to a CSV file.
        """
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="active_projects.csv"'

        writer = csv.writer(response)
        writer.writerow(['ID', 'Name', 'Description', 'Start Date', 'End Date'])

        today = timezone.now().date()
        active_projects = Project.objects.filter(start_date__lte=today, end_date__gte=today)
        for project in active_projects:
            writer.writerow([project.id, project.name, project.description, project.start_date, project.end_date])

        return response
    

class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    Restricted to Admins only.
    """
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserCreateSerializer
    permission_classes = [IsAdminUser]