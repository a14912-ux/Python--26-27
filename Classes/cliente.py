class Cliente:
    total_clientes = 0
    def __init__(self,nome,peso,altura):

        # Atributos da instancia
        self.nome = nome
        self.peso = peso
        self.altura = altura
        Cliente.total_clientes += 1

# Metodo especial

def __str__(self):
    return f"O(A) cliente {c1.nome} tem {c1.altura} e pesa {c1.peso} kg"

def __eq__(self,c1):
    return self.nome == c1.nome

# Metodo da classe

@classmethod
def procurar(cls, cliente_a_pesquisar):
    if cliente_a_pesquisar == "Ana":
        return True
    return False


c1 = Cliente("Ana",62,1.65)
c2 = Cliente("Maria",71,1.74)
c3 = Cliente("Maria",71,1.74)
lista = [c1,c2,c3]

print(c1)
print(c2)

if c1 == c2:
    print("OK")
if c2 == c3:
    print("Segundo OK")

print(f"Total Clientes: {Cliente.total_clientes}")

for c in lista:
    if Cliente.procurar(c.nome):
        print(c)