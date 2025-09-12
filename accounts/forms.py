from django import forms
from accounts.models import CustomUser , CustomUserProfile

class RegistrationForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput())
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = CustomUser
        fields = ['first_name' , 'last_name' , 'username' , 'email' , 'phone_number' , 'password']


    def clean(self):
        
        cleaned_data = super(RegistrationForm , self).clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError('Password does not match')




