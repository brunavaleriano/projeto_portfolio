from django.shortcuts import render
from core.models import Pessoal
from portfolio.models import Certificado, Projeto


def home(request):
    # Tenta pegar perfil do usuário logado, senão pega o primeiro (compatível com primeira entrega)
    pessoal = None
    if request.user.is_authenticated:
        pessoal = Pessoal.objects.filter(usuario=request.user).first()
    if not pessoal:
        pessoal = Pessoal.objects.first()

    certificados = Certificado.objects.all()

    return render(request, 'portfolio/home.html', {
        'pessoal': pessoal,
        'certificados': certificados
    })


def projetos(request):
    projetos = Projeto.objects.all()
    return render(request, 'portfolio/projetos.html', {
        'projetos': projetos
    })


def contato(request):
    pessoal = None
    if request.user.is_authenticated:
        pessoal = Pessoal.objects.filter(usuario=request.user).first()
    if not pessoal:
        pessoal = Pessoal.objects.first()

    return render(request, 'portfolio/contato.html', {
        'pessoal': pessoal
    })