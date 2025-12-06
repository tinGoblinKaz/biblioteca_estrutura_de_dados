from django.contrib import admin                                        
from .models import Autor, Livro                         

admin.site.site_header = "Administração do Sistema de Registros"         
admin.site.site_title = "Administração de Registros"                     
admin.site.register(Autor)                                               
admin.site.register(Livro)                                               
                                           