from django.forms import ModelForm,forms
from .models import *
class LoginForm(ModelForm):
    class Meta:
        model = User
        fields = ['Email', 'Password']
        labels = {
            'Email': 'Email',
            'Password': 'Password'
        }
    def get_user(self):
      return self.Email
        

class UserReg(ModelForm):
    class Meta:
        model = User
        fields = ['First_name', 'Second_name', 'Email', 'Password', 'Age']

        labels ={
            'First_name': 'First Name',
            'Second_name': 'Last Name',
            'Email': 'Email',
            'Password': 'Password',
            'Age': 'Age'
            }




        