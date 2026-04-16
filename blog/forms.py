from django import forms
from .models import Article,Eleve

class ArticleForm(forms.ModelForm):

    class Meta:
        model=Article
        fields='__all__'
class ConnexionForm(forms.Form):
    username=forms.CharField(max_length=100,label="Nom d'utilisateur")
    password=forms.CharField(max_length=200,label="Mot de passe",widget=forms.PasswordInput)
