from django.contrib import admin
from .models import Appointment
# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    #fields=('doctor','reason','prescription','duration','status',)
    ordering=('-created_at',)
    list_display=('doctor','patient','reason','duration','status','created_at',)
    list_filter=('status','doctor',)
    list_per_page=5
    search_fields=('doctor__user__first_name',
                   'doctor__user__last_name',
                   'patient__user__first_name',
                   'patient__user__last_name',)
    readonly_fields=('created_at','updated_at',)
    fieldsets=(
        ("Participants",{"fields":("doctor","patient")}),
        ("Planification",{"fields":("duration","status")}),
        ("Dossier",{"fields":("reason","prescription")}),
        ("suivi",{"fields":("created_at","updated_at")}),
    )
