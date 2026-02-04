from django.shortcuts import render,redirect
from myapp.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.contrib.auth import update_session_auth_hash

@login_required
def dashboard(request):
    return render(request,'dashboard.html')

def Registrationpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        role=request.POST.get('role')

        user_exist=CustomUserModel.objects.filter(username=username).exists()

        if user_exist:
            messages.warning(request,'User name  is already taken')
            return redirect('signup')
        if password==confirm_password:
            CustomUserModel.objects.create_user(
                username=username,
                password=password,
                user_type='Admin',

            )
            return redirect('loginpage')
    return render(request,'Registration.html')

def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect('dashboard')

    return render(request,'loginpage.html')

def logoutpage(request):
    logout(request)
    return redirect('loginpage') 

@login_required
def changepassword(request):
    current_user=request.user
    if request.method=='POST':
        current_password=request.POST.get('current_password')
        new_password=request.POST.get('new_password')
        confirm_password=request.POST.get('confirm_password')

        if check_password(current_password,current_user.password):
            if new_password  == confirm_password:
                 current_user.set_password(new_password)
                 current_user.save()
                 update_session_auth_hash(request,current_user)
                 return redirect('dashboard')
    return render(request,'changepassword.html')

@login_required
def Departmentlist(request):
    depdata=Department.objects.all()
    context={
        'depkey':depdata,
    }
    return render(request,'departmentlist.html',context)

@login_required
def DepartmentAdd(request):
    if request.method=='POST':
        name=request.POST.get('name')
        location=request.POST.get('location')
        Department.objects.create(
            name=name,
            location=location,
        )
        return redirect('Departmentlist')
    return render(request,'Departmentadd.html')

@login_required
def DepartmentEdit(request,id):
    depedit=Department.objects.get(id=id)
    context={
        'depeditkey':depedit,
    }
    if request.method=='POST':
        name=request.POST.get('name')
        location=request.POST.get('location')
        depedit.name=name
        depedit.location=location
        depedit.save()
        return redirect('Departmentlist')
    return render(request,'Departmentedit.html',context)

@login_required
def DepartmentDelete(request,id):
    Department.objects.get(id=id).delete()
    return redirect('Departmentlist')

@login_required
def DoctorAdd(request):
    deptadd=Department.objects.all()
    context={
        'deptaddkey':deptadd,
    }
    if request.method=='POST':
        name=request.POST.get('name')
        specialization=request.POST.get('specialization')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        department=request.POST.get('department')

        depiddata=Department.objects.get(id=department)


        Doctor.objects.create(
            name=name,
            specialization=specialization,
            phone=phone,
            email=email,
            department=depiddata,
        )
        return redirect('DoctorList')
    return render(request,'DoctorAdd.html',context)

@login_required
def DoctorList(request):
    ddata=Doctor.objects.all()
    context={
        'ddatakey':ddata,
    }
    return render(request,'DoctorList.html',context)

@login_required
def Docedit(request,id):
    deptadd=Department.objects.all()
    ddataedit=Doctor.objects.get(id=id)
    context={
        'ddatakey':ddataedit,
        'deptaddkey':deptadd,
    }
    if request.method=='POST':
        name=request.POST.get('name')
        specialization=request.POST.get('specialization')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        department=request.POST.get('department')

        depiddata=Department.objects.get(id=department)

        ddataedit.name=name
        ddataedit.specialization=specialization
        ddataedit.phone=phone
        ddataedit.email=email
        ddataedit.department=depiddata
        ddataedit.save()
        return redirect('DoctorList')
    return render(request,'Docedit.html',context)

@login_required
def Docdelete(request,id):
    Doctor.objects.get(id=id).delete()
    return redirect('DoctorList')


@login_required
def patientlist(request):
    patientdata=Patient.objects.all()
    context={
        'patkey':patientdata,
    }
    return render(request,'patientlist.html',context)

@login_required
def patientAdd(request):
    pdata=Doctor.objects.all()
    context={
        'ddatakey':pdata
    }
    if request.method=='POST':
        name=request.POST.get('name')
        username=request.POST.get('username')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        doctor=request.POST.get('doctor')

        patdata=Doctor.objects.get(id=doctor)

        user=CustomUserModel.objects.create_user(
            username=username,
            password='123',
            user_type='User',
        )
        if user:
            Patient.objects.create(
                pat_user=user,
                name=name,
                age=age,
                gender=gender,
                phone=phone,
                address=address,
                doctor=patdata,
            )
            return redirect('patientlist')

    return render(request,'patientAdd.html',context)


@login_required
def patedit(request,id):
    pdata=Doctor.objects.all()
    patedit=Patient.objects.get(id=id)
    context={
        'patdatakey':patedit,
        'ddatakey':pdata,
    }
    if request.method=='POST':
        name=request.POST.get('name')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        doctor=request.POST.get('doctor')

        patdata=Doctor.objects.get(id=doctor)

        patedit.name=name
        patedit.age=age
        patedit.gender=gender
        patedit.phone=phone
        patedit.address=address
        patedit.doctor=patdata
        patedit.save()
        return redirect('patientlist')
    return render(request,'patedit.html',context)

@login_required
def patdelete(request,id):
    Patient.objects.get(id=id).delete()
    return redirect('patientlist')

@login_required
def appointadd(request):

    pdata2=Patient.objects.all()
    ddata2=Doctor.objects.all()
    context={
        'pdata2key':pdata2,
        'ddata2key':ddata2,
    }
    
    if request.method=='POST':
        patient=request.POST.get('patient')
        doctor=request.POST.get('doctor')
        appointment_date=request.POST.get('appointment_date')
        status=request.POST.get('status')

        pdata1=Patient.objects.get(id=patient)
        ddata1=Doctor.objects.get(id=doctor)

        Appointment.objects.create(
            patient=pdata1,
            doctor=ddata1,
            appointment_date=appointment_date,
            status=status,

        )
        return redirect('appointlist')
    return render(request,'appointadd.html',context)

@login_required
def appointlist(request):
    appdatalist=Appointment.objects.all()
    context={
        'appdkey':appdatalist,
    }
    return render(request,'appointlist.html',context)

@login_required
def appoiDelete(request,id):
    Appointment.objects.get(id=id).delete()
    return redirect('appointlist')

@login_required
def appoiEdit(request,id):
    appliedit=Appointment.objects.get(id=id)
    pdata2=Patient.objects.all()
    ddata2=Doctor.objects.all()
    context={
        'pdata2key':pdata2,
        'ddata2key':ddata2,
        'applieditkey':appliedit,
    }
    
    if request.method=='POST':
        patient=request.POST.get('patient')
        doctor=request.POST.get('doctor')
        appointment_date=request.POST.get('appointment_date')
        status=request.POST.get('status')

        pdata1=Patient.objects.get(id=patient)
        ddata1=Doctor.objects.get(id=doctor)

        appliedit.patient=pdata1
        appliedit.doctor=ddata1
        appliedit.appointment_date=appointment_date
        appliedit.status=status
        appliedit.save()
        return redirect('appointlist')
    return render(request,'appoiEdit.html',context)