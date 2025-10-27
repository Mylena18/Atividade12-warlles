from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Produto  # importa o model Produto

def produto(request, nome):
    # busca o produto pelo nome passado na URL
    produto = get_object_or_404(Produto, nome=nome)
    
    # renderiza o template com os dados do produto
    return render(request, 'produto.html', {'produto': produto})

# Create your views here.
