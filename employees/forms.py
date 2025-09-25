from django import forms
from .models import Employee, Department


class EmployeeForm(forms.ModelForm):
    avatar = forms.ImageField(required=False, label="Profile picture")
    class Meta:
        model = Employee
        fields = ["avatar", "name", "birthdate", "email", "department", "description"]
        labels = {
            "name": "Fullname",
            "email": "Email",
            "birthdate": "Date of birth",
            "department": "Department",
            "avatar": "Profile picture",
            "description": "More about"
        }
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "required": True,
                "oninvalid": "this.setCustomValidity('Bạn chưa nhập họ tên!')",
                "oninput": "this.setCustomValidity('')"
            }),
            "birthdate": forms.DateInput(
                attrs={
                    "class": "form-control flatpickr",
                    "placeholder": "Chọn ngày sinh",
                    "autocomplete": "off"
                }
            ),
            "department": forms.Select(attrs={
                "class": "form-select",
                "required": True,
                "oninvalid": "this.setCustomValidity('Bạn chưa chọn bộ phận!')",
                "oninput": "this.setCustomValidity('')"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "oninvalid": "this.setCustomValidity('Bạn chưa nhập email hoặc email không hợp lệ!')",
                "oninput": "this.setCustomValidity('')",
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["department"].empty_label = "--- Chọn bộ phận ---"
    
