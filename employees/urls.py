from django.urls import path
from .views import (home_page, get_employee_detail, EmployeeListView, EmployeeCreateView, EmployeeUpdateView, EmployeeDeleteView )

urlpatterns = [
    path("", EmployeeListView.as_view(), name='employees-list'),
    path("<int:pk>/detail/", get_employee_detail , name='employees-detail'),
    path("create/", EmployeeCreateView.as_view(), name='employees-create'),
    path("<int:pk>/update/", EmployeeUpdateView.as_view(), name='employees-update'),
    path("<int:pk>/delete/", EmployeeDeleteView.as_view(), name='employees-delete')
]
