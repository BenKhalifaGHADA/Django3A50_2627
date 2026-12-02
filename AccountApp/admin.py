from django.contrib import admin
from .models import User,Speciality,Doctor,Patient
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(User)
#Formulaire de création d'un utilisateur personalisé 
#username+mot de passe+identité 
class CustomiseUser(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles",
         {"fields":("username","password","email")}),
    )
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display=('name',)
    search_fields=('name',)
    ordering=('name',)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display=('username','first_name','last_name','licence_number',)
    search_fields=('username',)
    ordering=('username',)
    let_per_page=5
    list_filter=('specialities','licence_number',)
    filter_horizontal=('specialities',)
    fieldsets=(
        ("Compte",{"fields":("username","first_name","last_name","email")}),
        ("Médecin",{"fields":("licence_number","phone","specialities")}),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
      list_display=('username','first_name','last_name',)
      search_fields=('username',)
      ordering=('username',)
      let_per_page=5
      list_filter=('national_id',)
      #filter_horizontal=('national_id',)
      fieldsets=(
            ("Compte",{"fields":("username","first_name","last_name","email","birth_date")}),
            ("Patient",{"fields":("phone","national_id")}),
        )

