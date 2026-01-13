from django import forms
from faculty_app.models import WorkLogModel

class WorkLogForm(forms.ModelForm):

    class Meta:

        model = WorkLogModel

        fields = ["batch","title","remarks","tommorows_topic","verified"]
        