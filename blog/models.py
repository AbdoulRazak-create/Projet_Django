from django.db import models

# Create your models here.

class Article(models.Model):
    nom=models.CharField(max_length=100)
    auteur=models.CharField(max_length=100)
    date=models.DateField(auto_now=True)

    def __str__(self):
        return "L'article {0} de {1}".format(self.nom,self.auteur)

class Eleve(models.Model):
    nom=models.CharField(verbose_name="Nom",max_length=100)
    prenom=models.CharField(verbose_name="Prenom",max_length=100)
    note=models.IntegerField(verbose_name="Note")

    def __str__(self):
        return "{0} {1} a {2}/20".format(self.nom,self.prenom,self.note)