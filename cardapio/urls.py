from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'cardapio'

urlpatterns = [
   path('', views.index, name='index'),
   path('disciplinas/', views.disciplinas_view, name='disciplinas'),
   path('seguranca/', views.seguranca_view, name='seguranca'),
   path('livro/', views.livro_view, name='livro_detalhe'),
   path('prioridade/', views.prioridade_view, name='prioridade'),
   path('alunos/', views.alunos_view, name='alunos'),
   path('itens/', views.lista_itens_view, name='lista_itens'),
   path('item/<int:id_item>/', views.detalhe_view, name='detalhe'),

]
