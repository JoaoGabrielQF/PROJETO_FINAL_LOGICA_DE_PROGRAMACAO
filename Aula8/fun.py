#ARQUIVO DE FUNÇÕES
# #importando as bibliotecas e essenciais
import json
import os
limpar = lambda: os.system('cls' if os.name == 'nt' else 'clear')
livros=[]
narq=''

# definindo a dunção do menu com as opçoes disponiveis, criando o crud
def menu():
    limpar()
    print(f'{"-"*50}MENU{"-"*50}')
    print('1 - adicionar livro')
    print('2 - listar livros')
    print('3 - atualizar livros')
    print('4 - excluir livro')
    print('5 - sair do sistema')

    opcao = int(input('informe a opção desejada: '))
    return opcao

def criar():
    global livros
    limpar()
    livro={}
    livro['nome'] = input('informe o nome do livro: ').strip().title()
    livro['genero'] = input('informe o gênero do livro : ')
    livro['autor'] = input('informe o autor: ').strip().lower()
    njson = input('insira o nome do arquivo da tabela dos livros: ').strip().lower()
    livros.append(livro)
    with open(fr'C:\GIT\projetos_finais\Aula8\{njson}', 'w', encoding= 'utf-8') as f:
        json.dump(livros,f,ensure_ascii=False, indent=4)

#criando a função de adicionar livros
def att():
    #adicionar livro no arquivo json
    global livros
    limpar()
    livro={}
    #alterar dados do json
    livro['nome'] = input('informe o nome do livro: ').strip().title()
    livro['genero'] = input('informe o gênero do livro : ')
    livro['autor'] = input('informe o autor: ').strip().lower()
    livros.append(livro)
    limpar()
    #insere o arquivo do livro no json
    njson = input('insira o nome da tabela do arquivo do livro: ').strip().lower()
    with open(fr'C:\GIT\projetos_finais\Aula8\{njson}', 'w', encoding= 'utf-8') as f:
        json.dump(livros,f,ensure_ascii=False, indent=4)

#criando a função de listar os livros na pasta
def rd():
    global livros
    limpar()
    #inserir o nome do arquivo json
    njson = input('insira o nome do arquivo da tabela dos livros: ').strip().lower()
    with open(fr'C:\GIT\projetos_finais\Aula8\{njson}', 'r', encoding= 'utf-8') as f:
        #escrevendo os livros do json na tela
        livros = json.load(f)
        for livro in livros:
            print(f'Nome: {livro["nome"]} - Gênero: {livro["genero"]} - Autor: {livro["autor"]}')
    input('aperte ENTER para continuar')

#criando a função de excluir os livros no json
def exc():
    excluir=[] #lista vazia para substituição
    global livros
    limpar()
    njson = input('insira o nome da tabela que deseja limpar: ').strip().lower()
    with open(fr'C:\GIT\projetos_finais\Aula8\{njson}', 'w', encoding= 'utf-8') as f:
        #substitui o json com uma lista vazia
        json.dump(excluir,f,ensure_ascii=False, indent=4)