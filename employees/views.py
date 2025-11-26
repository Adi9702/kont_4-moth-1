from django.shortcuts import render

# Create your views here.

from employees.models import Employee
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/index.html', {'employees': employees})