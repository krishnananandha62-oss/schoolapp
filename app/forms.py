from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from app.models import School,Student


class RegisterForm(UserCreationForm):
    class Meta:
        model = User

        fields = ('username', 'password1', 'password2', 'email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Remove help text for all fields
        for field_name, field in self.fields.items():
            field.help_text = None


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class AddSchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields = '__all__'


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Remove help text for all fields
        for field_name, field in self.fields.items():
            field.help_text = None

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields =( 'name','age','place' )