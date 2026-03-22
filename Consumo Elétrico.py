# Entrada de dados
aparelho = str(input("Digite o nome do seu aparelho:"))
potencia = float(input("Digite a potência do aparelho:"))
tempo = float(input("Digite o tempo de uso do aparelho:"))
# Processamento de dados
consumomensal = (potencia * tempo * 30) /1000
# Calculo de valor (Suposição)
preço = (consumomensal * 0.75)
# Saída de dados
print("Seu aprelho é", aparelho,)
print(f"E o seu consumo mensal é de {consumomensal:.2f} kWh")
print(f"Considerando que cada kWh seja 0.75 R$ ficará {preço:.2f} R$")