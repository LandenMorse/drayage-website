import re

from crispy_bootstrap5.bootstrap5 import FloatingField
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Submit
from django import forms
from django.conf import settings
from django.core.validators import RegexValidator
from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.widgets import ReCaptchaV2Checkbox

phone_regex = RegexValidator(r'^\+?1?\d{9,15}$', message='Phone number must be entered in the format: +999999999')
class EmailForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label='Email', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    phone_number=forms.CharField(label='Phone Number', widget=forms.TextInput(attrs={'class': 'form-control'}))
    message = forms.CharField(label='Message', widget=forms.Textarea(attrs={'class': 'form-control'}))
    recaptcha = ReCaptchaField(widget=ReCaptchaV2Checkbox())
    if getattr(settings, 'DEBUG', False):
        recaptcha.clean = lambda x: x[0]
    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']

        phone_number = phone_number.replace(" ", "")
        phone_number = phone_number.replace("-", "")
        if re.match(r'^\+?1?\d{9,15}$', phone_number):
            return phone_number
        else:
            raise forms.ValidationError(phone_number)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
     FloatingField("name"),
            FloatingField("email"),
            FloatingField("phone_number"),
            FloatingField("message"),
            Submit('submit', 'Submit', css_class='btn btn-danger'),
        )
