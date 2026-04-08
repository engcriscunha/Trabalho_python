#Mensagem de Boas Vindas e Cardápio
print("-"*10 + "Bem-vindo a Pizzaria da Cristiane Santos da Cunha"+ "-"*10)
print("-"*30 + "Cardápio" + "-"*31)
print("-" * 69)
print("-"*3 + "|" + " " *2 + "Tamanho" + " " * 2 + "|" + " " * 4 + "Pizza Salgada (PS)" + \
 " " * 4 + "|" + " " * 4 + "Pizza Doce (PD)" + " " * 3 + "|" + "-" *3)
print("-"*3 + "|" + " " *5 + "P" + " " * 5 + "|" + " " * 8 + "R$ 30.00" + \
 " " * 10 + "|" + " " * 6 + "R$ 34.00" + " " * 8 + "|" + "-" *3)
print("-"*3 + "|" + " " *5 + "M" + " " * 5 + "|" + " " * 8 + "R$ 45.00" + \
 " " * 10 + "|" + " " * 6 + "R$ 48.00" + " " * 8 + "|" + "-" *3)
print("-"*3 + "|" + " " *5 + "G" + " " * 5 + "|" + " " * 8 + "R$ 60.00" + \
 " " * 10 + "|" + " " * 6 + "R$ 66.00" + " " * 8 + "|" + "-" *3)

total = 0
valor = 0
while True:
    sabor = (input("Entre com o sabor desejado (PS/PD): "))

    if (sabor != "PS" and sabor != "PD"):
        print("Sabor inválido. Tente Novamente.")
        continue

    tamanho = (input("Entre com o tamanho desejado (P/M/G)"))

    if (tamanho != "P" and tamanho != "M" and tamanho != "G"):
        print("Tamanho inválido. Tente novamente.")
        continue
    #Pizza Salgada
    if (sabor == "PS"):
        if(tamanho == "P"):
            valor = 30.00
            print(f"Você pediu uma Pizza Salgada no tamanho P:{valor:.2f}")

        elif(tamanho == "M"):
            valor = 45.00
            print(f"Você pediu uma Pizza Salgada no tamanho M:{valor:.2f}")

        elif(tamanho == "G"):
            valor = 60.00
            print(f"Você pediu uma Pizza Salgada no tamanho G:{valor:.2f}")
    #Pizza Doce
    if (sabor == "PD"):
        if(tamanho == "P"):
            valor = 34.00
            print(f"Você pediu uma Pizza Doce no tamanho P:{valor:.2f}")

        elif(tamanho == "M"):
            valor = 48.00
            print(f"Você pediu uma Pizza Doce no tamanho M:{valor:.2f}")

        elif(tamanho == "G"):
            valor = 66.00
            print(f"Você pediu uma Pizza Doce no tamanho G:{valor:.2f}")
    #acumulador
    total += valor
    #realizar outro pedido
    pedir_mais = (input("Deseja pedir mais? (S/N): "))
    if (pedir_mais != "S"):
        break
#Valor total
print(f"O valor total a ser pago é de {total:.2f}")











