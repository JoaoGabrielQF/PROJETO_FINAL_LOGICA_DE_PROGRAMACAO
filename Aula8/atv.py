#ARQUIVO DE EXECUÇÃO
#importando as bibliotecas e essenciais
import json
import os
limpar = lambda: os.system('cls' if os.name == 'nt' else 'clear')
livros=[]
narq=''
from fun import menu, criar, att, rd, exc

#AS FUNÇÕES ESTAO NO ARQUIVO FUN.PY
while True:
    match menu():
        case 1:
            criar()
        case 2:
            rd()
        case 3:
            att()
        case 4:
            exc()
        case 5:
            print(' saindo do sistema...')
            break
        case _:
            print('opção inválida, tente novamente')
SystemExit