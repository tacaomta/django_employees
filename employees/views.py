from io import BytesIO
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView
from .models import Department, Employee
from .forms import EmployeeForm
from PIL import Image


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
    paginate_by = 15

def resize_image_by_height(image_file, target_width=300):
    img = Image.open(image_file)
    img = img.convert("RGB")

    width, height = img.size
    new_width = int((target_width / width) * height)
    img = img.resize((target_width, new_width), Image.Resampling.LANCZOS)

    buffer = BytesIO()
    img.save(buffer, format="JPEG")
    return ContentFile(buffer.getvalue())

class EmployeeCreateView(CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/emps_form.html'
    success_url = reverse_lazy('employees-list')

    def form_valid(self, form):
        self.object = form.save(commit=False)
        image = form.cleaned_data.get("avatar")
        if image and isinstance(image, InMemoryUploadedFile):
            file_object = resize_image_by_height(image, target_width=350)
            self.object.avatar.save(image.name, file_object, save=False)

        self.object.save()
        return super().form_valid(form)


class EmployeeUpdateView(UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'employees/emps_form.html'
    success_url = reverse_lazy('employees-list')

    def form_valid(self, form):
        self.object = form.save(commit=False)
        image = form.cleaned_data.get("avatar")
        if image and isinstance(image, InMemoryUploadedFile):
            file_object = resize_image_by_height(image, target_width=350)
            self.object.avatar.save(image.name, file_object, save=False)

        self.object.save()
        return super().form_valid(form)
    
class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'employees/emps_delete.html'
    success_url = reverse_lazy('employees-list')