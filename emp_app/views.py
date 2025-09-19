from django.shortcuts import render
from .models import Employee 
# Create your views here.
from datetime import date
from django.http import HttpResponse
from django.db.models import Q






def index(request):
    return render(request , 'index.html' )


def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    print(context)
    return render(request, 'view_all_emp.html', context)



def add_emp(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = int(request.POST['salary'])
        bonus = int(request.POST['bonus'])
        phone = int(request.POST['phone'])
        dept = int(request.POST['dept'])
        role = int(request.POST['role'])
        
        new_emp = Employee(first_name=first_name, last_name=last_name, salary=salary, bonus=bonus, phone=phone, dept_id =dept, role_id=role )
        new_emp.save()
        return render(request , 'add_emp.html' , {'success': 'Employee added successfully'})
                 

    elif request.method == 'GET':
        return render(request , 'add_emp.html' )

    else:
        return render(request , 'add_emp.html' , {'success': 'An error occurred, please try again'})


def remove_emp(request , emp_id=0):
    if emp_id:
        try:
            emp_to_be_removed = Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return render(request , 'remove_emp.html' , {'success': 'Employee removed successfully'})
        except:
            return render(request , 'remove_emp.html' , {'error': 'Please enter a valid Employee ID'})
    emps = Employee.objects.all()
    return render(request, 'remove_emp.html', {'emps': emps})
    
    return render(request , 'remove_emp.html' )

def filter_emp(request):
    
    if request.method == 'POST':
        name = request.POST['name']
        dept = request.POST['dept']
        role = request.POST['role']
        
        
        emps = Employee.objects.all()
        if name:
            emps = emps.filter(first_name__icontains=name) | emps.filter(last_name__icontains=name)
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)
        
        context = {
            'emps': emps
        }
        
        return render(request , 'filter_emp.html' , context)
    
    return render(request , 'filter_emp.html' )
   