from django.urls import path, re_path

from .views import home,ListView,CreerArticle,EditerArticle,SupprimerArticle,connexion,deconnexion
from .models import Article

urlpatterns=[
    re_path(r"^article/(?P<pk>\d+)$",home.as_view(),name="home"),
    re_path(r"connexion",connexion,name="connexion"),
    re_path(r"deconnexion",deconnexion,name="deconnexion"),
    re_path(r"^list$",ListView.as_view(template_name='blog/list.html',context_object_name='articles',model=Article),name="liste"),
    re_path(r"^creerArticle$",CreerArticle.as_view(),name="creerArticle"),
    re_path(r"^editerArticle/(?P<pk>\d+)$",EditerArticle.as_view(),name="editerArticle"),
    re_path(r"^supprimerArticle/(?P<pk>\d+)$",SupprimerArticle.as_view(),name="supprimerArticle"),
    
]