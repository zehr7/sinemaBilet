from django import forms
from .models import Comment

class CommentForm(forms.ModelForm): # Burayı ModelForm olarak düzelttik
    class Meta:
        model = Comment
        fields = ['user_name', 'content']
        widgets = {
            'user_name': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary', 
                'placeholder': 'Adınız'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-white border-secondary', 
                'rows': 3, 
                'placeholder': 'Yorumunuzu yazın...'
            }),
        }