from django.urls import path
from .views import alunoList,alunoCreate,alunoDetail,alunoUpdate


app_name = 'aluno'

urlpatterns = [
    path('', alunoList, name='list'),
    path('create/', alunoCreate, name='create'),
    path('detail/', alunoDetail, name='detail'),
    path('update/',alunoUpdate, name='update'),
]