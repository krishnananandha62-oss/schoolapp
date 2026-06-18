from django.shortcuts import render,redirect
from django.views import View
from app.forms import RegisterForm
from app.forms import LoginForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from app.forms import AddSchoolForm

from app.models import School
from app.forms import StudentForm


# Create your views here.

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Register(View):
    def post(self, request):
        form_instance = RegisterForm(request.POST)
        if form_instance.is_valid():
            print(form_instance.cleaned_data)
            form_instance.save()
            return redirect('login')

    def get(self, request):
        form_instance = RegisterForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html', context)

    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data.get("username")
            p = data.get("password")

            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                u = request.user
                print(u)
                return redirect('adminhome')

            elif user :
                login(request, user)
                u = request.user
                print(u)
                return redirect('student')
            else:

                messages.error(request, "Login unsuccessful . invalid user credentials")
                return redirect('login')


class AddSchool(View):
    def get(self, request):
        form_instance = AddSchoolForm(request.POST)
        context = {'form': form_instance}
        return render(request, 'addschool.html', context)

    def post(self, request):
        form_instance = AddSchoolForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('viewschool')

class ViewSchool(View):
    def get(self, request):
        s=School.objects.all()
        context = {'schools':s}
        return render(request, 'viewschool.html', context)

        # return render(request, 'viewschool.html')

class Delete(View):
    def get(self, request):
        st = Student.objects.get(user=request.user)
        st.delete()
        return render(request, 'viewschool.html')



class StudentHome(View):
    def get(self, request):
        return render(request, 'student.html')

class AdminHome(View):
    def get(self, request):
        return render(request, 'admin.html')

from app.models import Student
class SchoolDetails(View):
    def get(self, request,i):
        d = School.objects.get(id=i)

        can_join =True
        is_student=False

        try:
            st = Student.objects.get(user=request.user)
            can_join = False
            if st.school == d:
                is_student = True
        except:
            pass
        context = {'detail': d,'can_join':can_join,'is_student':is_student}
        return render(request, 'schooldetails.html', context)


class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('login')
class StudentJoin(View):
    def get(self,request,i):
        form_instance = StudentForm()
        context = {'form': form_instance}
        return render(request, 'studentjoin.html',context)



    def post(self, request,i):
        form_instance = StudentForm(request.POST)
        if form_instance.is_valid():
            st=form_instance.save(commit=False)


            s=School.objects.get(id=i)
            st.school=s

            u=request.user
            st.user=u
            st.save()
            return redirect('student')


