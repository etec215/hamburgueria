from sanduiche import Lanche
from cardapio import Cardapio
resposta = 's'
c = Cardapio()
while resposta == 's':

    ingredientes = []
    nome = input("nome do sanduíche")
    preco = float(input("preço do sanduíche"))
    quantosingredientes = int(input("escreva quantos ingredientes voc^quer adicionar?"))
    for i in range(4):
        ingrediente = input(f"informe o ingrediente")
        ingredientes.append(ingrediente)


        
    lanche1 = Lanche(nome,preco,ingrediente)
    lanche2 = Lanche(nome,preco,ingrediente)
    lanche3 = Lanche(nome,preco,ingrediente)
    lanche4 = Lanche(nome,preco,ingrediente)

    print(lanche1.nome)
    print(lanche2.nome)
    print(lanche3.nome) 
    print(lanche4.nome)
    c = Cardapio()
    c.adicionarItem(lanche)
    resposta = input("deseja adicionar outro item ao cardápio(s/n):")
    #fim do laço while
def exibirLanche(self):
    # EXIBE OS DADOS DO LANCHE CADASTRADO (NOME, PREÇO E INGREDIENTES[])
    # CRIANDO O OBJETO DA CLASSE LANCHE DENTRO DO LAÇO
    # ADICIONANDO O LANCHE AO CARDÁPIO "C"
    c.adicionarItem(Lanche)

    print(f"SANDUÍCHE:{self.nome};Preco:{self.preco};Ingredientes:{self.ingrediente}")
# FIM DA CLASSE