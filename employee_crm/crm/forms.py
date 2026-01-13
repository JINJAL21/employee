from django import forms

class UserregistrationForm(forms.Form):

    username = forms.CharField(max_length=20)

    password = forms.CharField(max_length=30)