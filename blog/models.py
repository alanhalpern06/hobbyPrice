from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
# Create your models here.

class Post(models.Model):

    OPCOES_CATEGORIA = [
        ("ARMAS","Armas" ),
        ("EQUIPAMENTO", "Equipamento" ),
        ("ESTRATEGIA","Estrategia" ),
        ("GERAL","Geral")
    ]
    
    nome = models.CharField(max_length=100,null=False,blank=False)
    legenda = models.CharField(max_length=150,null=False,blank=False)
    categoria = models.CharField(max_length=150,choices=OPCOES_CATEGORIA,default='')
    texto = models.TextField(null=False,blank=False)
    imagem = models.ImageField(upload_to="fotos/%Y/%m/%d/", blank=True)
    publicado = models.DateTimeField(default=datetime.now,blank=False )
    usuario = models.ForeignKey(to=User,on_delete=models.SET_NULL,null=True,blank=False,related_name="user",)