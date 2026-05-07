from django.shortcuts import render

def lista_view(request):
    return render(request,'aluno/lista.html')

def novo_view(request):
    return render(request, 'aluno/novo.html')

def detalhe_view(request):
    return render(request,'aluno/detalhe.html' )