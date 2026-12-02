from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your views here.

#Validators réutilisables
phone_validator=RegexValidator(regex=r'^\d{8}$', 
                               message="Phone number must be 8 digits.")
cin_validator=RegexValidator(regex=r'^\d{8}$', 
                               message="CIN must be 8 digits.")
def validate_past_date(value):
    if value>=timezone.localdate():
        raise ValidationError("Birth date must be in the past.")

class User(AbstractUser):
    pass

class Speciality(models.Model):
    name=models.CharField(max_length=50, unique=True)
    class Meta:
        verbose_name="Spécialité"
        verbose_name_plural="Specialités" 
    def __str__(self):
        return self.name
# Create your models here.
class Doctor(User):
    licence_number=models.CharField(max_length=6, 
                                    unique=True, 
                                    validators=[MinLengthValidator(6)])
    phone=models.CharField(max_length=8,
                           validators=[phone_validator],
                           )
    specialities=models.ManyToManyField(
        Speciality,
        related_name="doctors",
    )
    class Meta:
        verbose_name="Médécin"
        verbose_name_plural="Médecins"
class Patient(User):
    phone=models.CharField(max_length=8,
                           validators=[phone_validator],
                           )
    national_id=models.CharField(max_length=8, unique=True,
                                 validators=[])
    class Meta:
        verbose_name="Patient"
        verbose_name_plural="Patients"    
    #method1
    #birth_date=models.DateField(validators=[validate_past_date])
    
    #Method2
    birth_date=models.DateField(validators=[validate_past_date])
    
   # def clean(self):
    #    if self.birth_date>=timezone.localdate():
      #      raise ValidationError("Birth date must be in the past.")
#▪	birth_date doit être antérieure à la date du jour : 
#▪	Méthode 1 : écrire une fonction validator (par exemple validate_past_date(value), comparant avec timezone.localdate()) et l'ajouter au champ. 
#▪	Méthode 2 : validation dans clean().
