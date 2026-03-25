from django.db import models
from django.core.validators import FileExtensionValidator

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator

class Projecten(models.Model):
    Titel = models.CharField(max_length=50)
    Volgnummer = models.IntegerField(default=1)
    Klas = models.CharField(max_length=10)
    Document = models.FileField(
        upload_to='projecten/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
        blank=True,
        null=True
    )
    Ingediend = models.BooleanField(default=False)

    # Voeg de leerling toe
    leerling = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        limit_choices_to={'groups__name': 'Leerlingen'},
        related_name='projecten',
    )

    # Voeg de jury toe
    jury = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        limit_choices_to={'groups__name': 'Jury'},
        related_name='projecten_Jury',
    )

    def __str__(self):
        return self.Titel
