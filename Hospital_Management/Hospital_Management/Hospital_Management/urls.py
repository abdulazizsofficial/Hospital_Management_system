
from django.contrib import admin
from django.urls import path
from myapp.views  import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/',dashboard,name='dashboard'),
    path('signup/',Registrationpage,name='signup'),
    path('',loginpage,name='loginpage'),
    path('logoutpage/',logoutpage,name='logoutpage'),
    path('changepassword/',changepassword,name='changepassword'),

    path('Departmentlist/',Departmentlist,name='Departmentlist'),
    path('DepartmentAdd/',DepartmentAdd,name='DepartmentAdd'),
    path('DepartmentEdit/<int:id>',DepartmentEdit,name='DepartmentEdit'),
    path('DepartmentDelete/<int:id>',DepartmentDelete,name='DepartmentDelete'),

    path('DoctorAdd/',DoctorAdd,name='DoctorAdd'),
    path('DoctorList/',DoctorList,name='DoctorList'),
    path('Docedit/<int:id>',Docedit,name='Docedit'),
    path('Docdelete/<int:id>',Docdelete,name='Docdelete'),

    path('patientAdd/',patientAdd,name='patientAdd'),
    path('patientlist/',patientlist,name='patientlist'),
    path('patedit/<int:id>',patedit,name='patedit'),
    path('patdelete/<int:id>',patdelete,name='patdelete'),

    path('appointadd/',appointadd,name='appointadd'),
    path('appointlist/',appointlist,name='appointlist'),
    path('appoiDelete/<int:id>',appoiDelete,name='appoiDelete'),
    path('appoiEdit/<int:id>',appoiEdit,name='appoiEdit'),
]
