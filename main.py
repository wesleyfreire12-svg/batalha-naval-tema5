import random

class BatalhaNaval:
    def __init__(self, tamanho=5):
        self.tamanho = tamanho
        # Cria o oceano (tabuleiro)
        self.grade = [["~"] * tamanho for _ in range(tamanho)]
        # Esconde o navio em uma coordenada aleatória
        self.navio_lin = random.randint(0, tamanho - 1)
        self.navio_col = random.randint(0, tamanho - 1)

    def exibir(self):
        print("\n  0 1 2 3 4")
        for i, linha in enumerate(self.grade):
            print(f"{i} {' '.join(linha)}")

    def jogar(self):
        print("--- Batalha Naval Iniciada! ---")
        while True:
            self.exibir()
            try:
                l = int(input("\nAlvo na Linha: "))
                c = int(input("Alvo na Coluna: "))
                
                if l == self.navio_lin and c == self.navio_col:
                    print("BUM! Navio afundado!")
                    self.grade[l][c] = "X"
                    self.exibir()
                    break
                else:
                    print("Água! Tente outro alvo.")
                    self.grade[l][c] = "O"
            except (ValueError, IndexError):
                print("Coordenada inválida! Tente números de 0 a 4.")

if __name__ == "__main__":
    jogo = BatalhaNaval()
    jogo.jogar()
