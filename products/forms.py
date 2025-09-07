from django import forms
from .models import Messages

class MessageForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'content__section-input', 'placeholder': 'Имя',
    }))
    email = forms.CharField(widget=forms.EmailInput(attrs={
        'class': 'content__section-input', 'placeholder': 'Email',
    }))
    message = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'content__section-input', 'placeholder': 'Сообщение',
    }))

    class Meta:
        model = Messages
        fields = ('name', 'email', 'message')
