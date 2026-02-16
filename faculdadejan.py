import csv

class Imovel:
    def __init__(self, tipo, quartos=1, garagem=False, vagas_extra=0, possui_criancas=True):
        self.tipo = tipo.lower()
        self.quartos = quartos
        self.garagem = garagem
        self.vagas_extra = vagas_extra
        self.possui_criancas = possui_criancas

    def calcular_aluguel(self):
        valor = 0

        if self.tipo == "apartamento":
            valor = 700
            if self.quartos == 2:
                valor += 200
            if self.garagem:
                valor += 300
            if not self.possui_criancas:
                valor *= 0.95  # desconto de 5%

        elif self.tipo == "casa":
            valor = 900
            if self.quartos == 2:
                valor += 250
            if self.garagem:
                valor += 300

        elif self.tipo == "estudio":
            valor = 1200
            if self.garagem:
                valor += 250
                if self.vagas_extra > 0:
                    valor += self.vagas_extra * 60

        return round(valor, 2)


class Orcamento:
    def __init__(self, aluguel_mensal):
        self.aluguel = aluguel_mensal
        self.valor_contrato = 2000

    def parcelas_contrato(self, vezes=5):
        return round(self.valor_contrato / vezes, 2)

    def gerar_csv(self):
        with open("parcelas.csv", "w", newline="", encoding="utf-8") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["Mês", "Valor do Aluguel"])

            for mes in range(1, 13):
                writer.writerow([mes, self.aluguel])


# ===== PROGRAMA PRINCIPAL =====

imovel = Imovel(
    tipo="apartamento",
    quartos=2,
    garagem=True,
    possui_criancas=False
)

valor_aluguel = imovel.calcular_aluguel()
orcamento = Orcamento(valor_aluguel)

print(f"Valor do aluguel mensal: R$ {valor_aluguel}")
print(f"Contrato: 5x de R$ {orcamento.parcelas_contrato()}")

orcamento.gerar_csv()
print("Arquivo CSV gerado com sucesso!")