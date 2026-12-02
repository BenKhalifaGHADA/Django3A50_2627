from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your views here.
# Create your models here.
class Status(models.TextChoices):
    PENDING='PENDING','En attente',
    CONFIRMED='CONFIRMED', 'Confirmé',
    CANCELLED='CANCELLED', 'Annule'
class Appointment(models.Model):
    reason=models.TextField()
    prescription=models.FileField(
        upload_to='prescription/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    duration=models.PositiveIntegerField (default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    status=models.CharField(choices=Status.choices,default=Status.PENDING)

    patient=models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointment'

    )
    doctor=models.ForeignKey(
        'AccountApp.Doctor',
         on_delete=models.CASCADE,
         related_name='appointment'
    )

