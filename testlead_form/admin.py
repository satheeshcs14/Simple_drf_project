
# Register your models here.
from django.contrib import admin
from testlead_form.models import StudentForm

@admin.register(StudentForm)
class StudentFormAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'name', 'gender', 'college', 'batch', 'degree', 'grade')
