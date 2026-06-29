from django.shortcuts import render

def index(request):
    contexto = {'nome': 'Estudante IFRN'}
    return render(request, 'index.html', contexto)

def disciplinas_view(request):
    lista_disciplinas = ["Django", "Python", "HTML"]
    contexto = {
        'disciplinas': lista_disciplinas
    }
    return render(request, 'disciplinas.html', contexto)

def seguranca_view(request):
    autorizado = True
    mostrar_alerta = True

    contexto = {
        'autorizado': autorizado,
        'mostrar_alerta': mostrar_alerta
    }
    return render(request, 'seguranca.html', contexto)

def livro_view(request):
    dicionario_livro = {
        'titulo': 'Desbravando o Django',
        'autor': 'Prof. Raphael Muniz',
        'ano': '2026'
    }

    contexto = {
        'livro': dicionario_livro
    }
    return render(request, 'livro.html', contexto)

def prioridade_view(request):
    # Variável representando o nível (1 a 3)
    nivel = 2

    contexto = {
        'nivel_prioridade': nivel
    }
    return render(request, 'prioridade.html', contexto)

def alunos_view(request):
    # Lista complexa contendo dicionários
    lista_alunos = [
        {'nome': 'Maria Silva', 'matricula': '2026001'},
        {'nome': 'João Pedro', 'matricula': '2026002'},
        {'nome': 'Clara Souza', 'matricula': '2026003'},
    ]

    contexto = {
        'alunos': lista_alunos
    }
    return render(request, 'alunos.html', contexto)

def lista_itens_view(request):
    itens = [
        {'id': 1, 'nome': 'Teclado'},
        {'id': 2, 'nome': 'Monitor'}
    ]
    return render(request, 'lista.html', {'itens': itens})

def detalhe_view(request, id_item):
    return render(request, 'detalhe.html', {'id': id_item})