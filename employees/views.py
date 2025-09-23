from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Department, Employee


emps_list = [
    {'name': 'Nguyễn Văn Bình', 'age': 23, 'phone': '0963065936'},
    {'name': 'Hà Minh Phương', 'age': 23, 'phone': '0963065937'},
    {'name': 'Nguyễn Minh Ngọc', 'age': 22, 'phone': '0963065956'}
]

def home_page(request):
    emps = {'emps': emps_list}
    return render(request, 'employees/emps.html', emps)

def get_employee_detail(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    return render(request, "employees/emps_detail.html", {"emp": emp})


class EmployeeListView(ListView):
    model = Employee
    context_object_name = 'emps'
    template_name = 'employees/emps.html'
