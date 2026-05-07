from django.urls import path
from .views import lista_view, novo_view, detalhe_view

app_name = 'aluno'

urlpatterns = [
    path('lista/', lista_view, name='lista' ),
    path('novo/', novo_view, name='novo' ),
    path('detalhe/', detalhe_view, name='detalhe' ),
]


