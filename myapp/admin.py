from django.contrib import admin
from myapp.models import school

# Register your models here.
class school_admin(admin.ModelAdmin):
    list_display = ['sch_id','sch_name']

admin.site.register(school,school_admin)