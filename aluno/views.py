from django.shortcuts import render

def alunoList(request):
    return render(request, 'aluno/list.html')

def alunoCreate(request):
    return render(request, 'aluno/create.html')

def alunoDetail(request):
    return render(request, 'aluno/detail.html')

def alunoUpdate(request):
    return render(request, 'aluno/update.html') 