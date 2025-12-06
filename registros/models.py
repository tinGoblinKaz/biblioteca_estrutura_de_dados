from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):                                                      
        return f"Autor: {self.nome}"

class Livro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    disponiveis = models.IntegerField()
    
    def __str__(self):
        return f"O livro {self.titulo} tem {str(self.disponiveis)} exemplares disponíveis nessa biblioteca."

