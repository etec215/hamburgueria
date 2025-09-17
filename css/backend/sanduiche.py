class Lanche:
    def __init__(self,nome, ingredientes,preco):
        self.nome = nome
        self.ingredientes = ingredientes
        self.preco = preco

lanche1 = Lanche('x-salada')
lanche2 = Lanche('x-bacon')
lanche3 = Lanche('x-egg')
lanche4 = Lanche('x-tudo')
print(lanche1.nome)
print(lanche2.nome)
print(lanche3.nome)
print(lanche4.nome)
ingredientes = ['pao, hamburguer, tomate,alface, maionese,ketchup', 'batata palha']
preco = ['10,00', '15,00', '12,00', '25,00']














sanduiches = [] # CRIADA A LISTA VAZIA DE SANDUICHES
for i in range(4): # LAÇO PARA CADASTRAR 4 SANDUÍCHES
   sanduiche = input("nome do novo sanduíche:")
   sanduiches.append(sanduiche) # ADICIONA O SANDUICHE Á LISTA SANDUICHES

# LAÇO PARA EXIBIR OS SANDUICHES CADASTRADOS
for sanduiche in sanduiches:
    print(f" lanche: {sanduiches}") 



