from django.contrib import admin
from .models import Employee, Dep, Role
# Register your models here.

admin.site.register(Employee)
admin.site.register(Dep)
admin.site.register(Role)

