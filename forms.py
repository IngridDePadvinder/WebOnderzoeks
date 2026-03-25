from django.forms import ModelForm
from .models import Projecten

class ProjectUploadForm(ModelForm):
    class Meta:
        model = Projecten
        fields = ['Klas', 'Titel', 'Document']