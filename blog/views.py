from django.shortcuts import render,redirect
from django.urls import reverse_lazy,reverse
from django.views.generic import DetailView,ListView,CreateView,UpdateView,DeleteView
from django.contrib.auth import authenticate,login,logout
from .models import Article
from .forms import ArticleForm, ConnexionForm
from django.contrib.auth.decorators import login_required
# Create your views here.

class home(DetailView):
    model=Article
    template_name='blog/home.html'
    context_object_name='article'

class CreerArticle(CreateView):
    model=Article
    form_class=ArticleForm
    template_name="blog/creerArticle.html"
    success_url=reverse_lazy('liste')
    

class EditerArticle(UpdateView):
    model=Article
    form_class=ArticleForm
    template_name="blog/creerArticle.html"
    success_url=reverse_lazy('liste')

class SupprimerArticle(DeleteView):
    model=Article
    template_name="blog/supprimerArticle.html"
    context_object_name='article'
    success_url=reverse_lazy('liste')

def connexion(request):
    error=False
    if request.method=="POST":
        form=ConnexionForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=authenticate(username=username,password=password)
            if user:
                login(request,user)
            else:
                error=True
    else:
        form=ConnexionForm()
    return(render(request,"blog/connecter.html",locals()))
@login_required(login_url='connexion')
def deconnexion(request):
    logout(request)
    return redirect(reverse('connexion'))
    