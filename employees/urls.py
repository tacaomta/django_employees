from django.urls import path
from .views import home_page, get_employee_detail, EmployeeListView

urlpatterns = [
    path("", EmployeeListView.as_view(), name='employees-list'),
    path("<int:pk>/detail/", get_employee_detail , name='employees-detail')
]