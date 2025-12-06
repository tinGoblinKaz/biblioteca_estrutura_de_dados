# INTEGRANTES DO GRUPO
1. Lucas Alves da Cruz
2. Lucas Meirelles
3. Isabel Marçano Moura da Paz
4. Francisco Giulliano Duarte Silva

# DESCRIÇÃO DO PROJETO
Um sistema de biblioteca que registra os autores e seus emails, os livros deles e quantas unidades disponíveis na biblioteca

# COMPETÊNCIAS
1. Models(ORM)
    * Pelo menos dois models: 
        Autor e Livro 
    * Usar pelo menos 1 ForeignKey: 
        3 usados(nome, email, título e unidades disponíveis) 
    * Usar diferentes tipos de campos (CharField, IntegerField, DateTimeField, DecimalField, EmailField etc.):
        CharField, IntegerField, EmailField utilizados
    * Implementar método __str__: 
        Implementado

2. Admin Django
    * Registrar todos os models:
    Todos os models registrados

3. Relacionamento entre Models:
    * Relacionamento One-To-Many: O autor pode ter diversos livros registrados

4. Prints:
![Print do registro do livro](livro.png)        
![Print do registro do autor](autor.png)        
![Outro print mostrando livro](alteracao.png)    

5. Instruções:
* Abra o  terminal no projeto
* Ative o ambiente virtual com o comando .\venv\Scripts\Activate.ps1 no powershell
* Instale o django com o comando pip install django
* Use o comando python manage.py migrate só pra garantir que as migrações estão em dia
* Crie um superusuario com o comando python manage.py createsuperuser para que vc possa agir como administrador
* Ligue o servidor com python manage.py runserver e clique segurando ctrl no endereço
* Faça o login
* Registre quantos livros/autores o seu coração mandar na biblioteca
* Beijos e abraços e boas férias, William