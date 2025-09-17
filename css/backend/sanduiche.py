class Lanche:
    def __init__(self,nome, preco,ingredientes):
        self.nome = nome
        self.ingredientes = ingredientes
        self.preco = preco

ingredientes = []
nome = input("nome do sanduíche")
preco = float(input("preço do sanduíche"))
for item in range(6):
    ingrediente = input(f"informe o ingrediente{item+1}:")
    ingredientes.append(ingrediente)


    
lanche1 = Lanche(nome,preco,ingrediente)
lanche2 = Lanche(nome,preco,ingrediente)
lanche3 = Lanche(nome,preco,ingrediente)
lanche4 = Lanche(nome,preco,ingrediente)

print(lanche1.nome)
print(lanche2.nome)
print(lanche3.nome) 
print(lanche4.nome)















sanduiches = [] # CRIADA A LISTA VAZIA DE SANDUICHES
for i in range(4): # LAÇO PARA CADASTRAR 4 SANDUÍCHES
   sanduiche = input("nome do novo sanduíche:")
   sanduiches.append(sanduiche) # ADICIONA O SANDUICHE Á LISTA SANDUICHES

# LAÇO PARA EXIBIR OS SANDUICHES CADASTRADOS
for sanduiche in sanduiches:
    print(f" lanche: {sanduiches}") 



