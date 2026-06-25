from django import forms
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MaxLengthValidator


def validate_not_gmail(value):
     if value.find('@gmail') != -1:
         raise ValidationError(
             'Gmail is not Allowed',
             params = {'value':value},
         )
class loginForm(forms.Form):
          full_name = forms.CharField(validators= [MinLengthValidator(5,message='must be 5 and more character'), MaxLengthValidator(50)])
          
          email = forms.EmailField(min_length=5 , max_length=25 , validators=[validate_email,validate_not_gmail])
          
          password = forms.CharField(validators=[MinLengthValidator(8, message= 'password must be more than 8 characters'),MaxLengthValidator(20, message= ' password must below 20 character')])