from django.shortcuts import render
from django.views.generic import View
from crm.models import EmployeeModel
from crm.forms import UserregistrationForm

# Create your views here.

#to create or add employee details

class CreateemployeeView(View):

    def get(self,request):

        return render(request,"add_employee.html")

    def post(self,request):

        print(request.POST)

        EmployeeModel.objects.create(name = request.POST.get('username'),
                                     role = request.POST.get('userrole'),
                                     place = request.POST.get('userplace'),
                                     salary = request.POST.get('usersalary'))

        return render(request,"add_employee.html")


#to list all the employee from model
#methods required : get
#model_name.objects.all()

class EmployeelistView(View):

    def get(self,request):

        data = EmployeeModel.objects.all()

        return render(request,"employee_list.html",{"data": data})

#to update employee detail

class EmployeeUpdateView(View):

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id=update_id)

        return render(request,"emp_update.html",{"emp_data":emp_data})

    def post(self,request,**kwargs):

        update_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id=update_id)

        print(request.POST)

        emp_data.name = request.POST.get("username")

        emp_data.role = request.POST.get("userrole")

        emp_data.place = request.POST.get("userplace")

        emp_data.salary = request.POST.get("usersalary")

        emp_data.save()

        return render(request,"emp_update.html")

#to delete an employee

class EmployeedeleteView(View):

    def get(self,request):

        emp_data = EmployeeModel.objects.get(id=2)

        emp_data.delete()

        return render(request,"add_employee.html")


#to retreive an employee

class EmployeeretreiveView(View):

    def get(self,request,**kwargs):

        retreive_id = kwargs.get("pk")

        emp_data = EmployeeModel.objects.get(id = retreive_id)

        return render(request,"emp_details.html",{"emp_data":emp_data})


# user register form using forms.py
         
class UserregistrationView(View):

    def get(self,request):

        form = UserregistrationForm()

        return render(request,"register.html",{"form":form})
        


#get method >> get request fetches values from the database and fills the input field with current value
#post method >> collects the updated data from request.POST and saves it to database