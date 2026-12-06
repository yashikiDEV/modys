
# parte do pacote modys
#------------------------------------------------------------------------------
# 1) define uma area do codigo para ser a tela(toda saida do terminal nessa area)
# e define quando a saida deve ser eliminada do terminal

# decide onde fica a tela
def def_tela():
    print('\033[s', end='')
#limpa a tela
def limpar_tela():
    print('\033[u\033[J', end='', flush=True)
#-----------------------------------------------------------------------------