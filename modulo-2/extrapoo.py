# 1 
class Lampada:
    def __init__(self, local):
        self.local = local
        self.ligada = False

    def ligar(self):
        if not self.ligada:
            self.ligada = True
            return True
        return False

    def desligar(self):
        if self.ligada:
            self.ligada = False
            return True
        return False

lampada_entrada = Lampada("Entrada")
lampada_fundo = Lampada("Fundo")

print(lampada_entrada.ligar())
print(lampada_entrada.ligar())
print(lampada_entrada.desligar())
print(lampada_entrada.desligar())

# 2
print("---------------------------------------")

class Placar:
    def __init__(self, jogador):
        self.jogador = jogador
        self.pontos = 0

    def marcar(self, quantidade):
        if quantidade > 0:
            self.pontos = self.pontos + quantidade
            return True
        return False

    def consultar_pontos(self):
        return self.pontos

placar = Placar("Lia")
print(placar.marcar(3))
print(placar.marcar(2))
print(placar.marcar(0))
print(placar.marcar(-1))

pontuacao_atual = placar.consultar_pontos()
print(pontuacao_atual * 2)

# 3
print("------------------------------------")

class Reservatorio:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.nivel = 0

    def adicionar(self, litros):
        if litros > 0 and (self.nivel + litros) <= self.capacidade:
            self.nivel = self.nivel + litros
            return True
        return False

    def retirar(self, litros):
        if litros > 0 and (self.nivel - litros) >= 0:
            self.nivel = self.nivel - litros
            return True
        return False

    def espaco_disponivel(self):
        return self.capacidade - self.nivel

reservatorio = Reservatorio(100)
print(reservatorio.adicionar(60))
print(reservatorio.adicionar(50))
print(reservatorio.retirar(20))
print(reservatorio.adicionar(60))
print(reservatorio.retirar(100))
print(reservatorio.retirar(1))
print(reservatorio.adicionar(0))

# 4
print("----------------------------------")

class Leitura:
    def __init__(self, titulo, total_paginas):
        self.titulo = titulo
        self.total_paginas = total_paginas
        self.paginas_lidas = 0

    def avancar(self, quantidade):
        if quantidade > 0 and (self.paginas_lidas + quantidade) <= self.total_paginas:
            self.paginas_lidas = self.paginas_lidas + quantidade
            return True
        return False

    def paginas_restantes(self):
        return self.total_paginas - self.paginas_lidas

    def concluida(self):
        return self.paginas_lidas == self.total_paginas

leitura1 = Leitura("Livro A", 120)
leitura2 = Leitura("Livro B", 80)

print(leitura1.avancar(30))
print(leitura1.avancar(100))
print(leitura1.avancar(90))

# 5
print("-------------------------------")

class Playlist:
    def __init__(self, nome):
        self.nome = nome
        self.musicas = []

    def adicionar(self, titulo):
        if titulo != "" and titulo not in self.musicas:
            self.musicas.append(titulo)
            return True
        return False

    def quantidade_musicas(self):
        return len(self.musicas)

estudo = Playlist("Estudo")
viagem = Playlist("Viagem")

print(estudo.adicionar("Chuva"))
print(estudo.adicionar("Piano"))
print(estudo.adicionar("Chuva"))
print(estudo.adicionar(""))

viagem.adicionar("Estrada")

print(estudo.nome, estudo.musicas, estudo.quantidade_musicas())
print(viagem.nome, viagem.musicas, viagem.quantidade_musicas())

for musica in estudo.musicas:
    print(musica)

# 6
print("--------------------------------")

class Marcador:
    def __init__(self, valor):
        self.valor = valor

    def somar(self, quantidade):
        self.valor = self.valor + quantidade

primeiro = Marcador(10)
atalho = primeiro
segundo = Marcador(10)

atalho.somar(5)
segundo.somar(2)
print(primeiro.valor)
print(atalho.valor)
print(segundo.valor)

atalho = segundo
atalho.somar(3)
print(segundo.valor)

# 7
print("--------------------------------------------------")

class Oficina:
    def __init__(self, nome, capacidade):
        self.nome = nome
        self.capacidade = capacidade
        self.inscritos = 0

    def inscrever(self):
        if self.inscritos < self.capacidade:
            self.inscritos = self.inscritos + 1
            return True
        return False

    def cancelar(self):
        if self.inscritos > 0:
            self.inscritos = self.inscritos - 1
            return True
        return False

    def vagas_disponiveis(self):
        return self.capacidade - self.inscritos

oficinas = [
    Oficina("Robótica", 2),
    Oficina("Desenho", 3),
    Oficina("Música", 1)
]

oficinas[0].inscrever()
oficinas[0].inscrever()
oficinas[0].inscrever()

oficinas[1].inscrever()

total_inscritos = 0
total_vagas = 0
oficinas_lotadas = 0

for oficina in oficinas:
    print(f"Oficina: {oficina.nome} | Inscritos: {oficina.inscritos} | Vagas disponíveis: {oficina.vagas_disponiveis()}")
    total_inscritos = total_inscritos + oficina.inscritos
    total_vagas = total_vagas + oficina.vagas_disponiveis()
    if oficina.vagas_disponiveis() == 0:
        oficinas_lotadas = oficinas_lotadas + 1

print(f"Total de inscritos: {total_inscritos}")
print(f"Total de vagas disponíveis: {total_vagas}")
print(f"Quantidade de oficinas lotadas: {oficinas_lotadas}")