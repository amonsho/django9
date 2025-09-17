from django import forms
from .models import User,Profil

class UserForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username','email','age', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class ProfilForm(forms.ModelForm):

    class Meta:
        model = Profil
        fields = ['bio','photo']


class LoginForm(forms.Form):
    username = forms.CharField(label='Имя пользователя')
    password = forms.CharField(widget=forms.PasswordInput, label='Пароль')