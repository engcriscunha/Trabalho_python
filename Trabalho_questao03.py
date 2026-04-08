#Função escolha tipo de madeira
def escolha_tipo():

    print("Bem vindo a Madereira da Lenhadora Cristiane Santos da Cunha")
    while True:
        print("Entre com o Tipo de Madeira Desejado")
        print("PIN - Tora de Pinho")
        print("PER - Tora de Peroba")
        print("MOG - Tora de Mogno")
        print("IPE - Tora de Ipê")
        print("IMB - Tora de Imbuia")
        tipo_de_madeira = input(">> ")

        if (tipo_de_madeira != "PIN" and tipo_de_madeira != "PER" and tipo_de_madeira != "MOG"\
               and tipo_de_madeira != "IPE" and tipo_de_madeira != "IMB"):
            print("Escolha inválida, entre com o modelo novamente.")
            continue

        #Retorna o valor do tipo de madeira
        global valor
        valor = 0

        if (tipo_de_madeira == "PIN"):
            valor = 150.40
            return valor

        elif (tipo_de_madeira == "PER"):
            valor = 170.20
            return valor

        elif (tipo_de_madeira == "MOG"):
            valor = 190.90
            return valor

        elif (tipo_de_madeira == "IPE"):
            valor = 210.10
            return valor

        elif (tipo_de_madeira == "IMB"):
            valor = 220.70
            return valor

        total1 += valor

#Função quantidade de toras
def qtd_toras():
    while True:
        try:
            quantidade = int(input("Entre com a quantidade de toras m3): "))

        except ValueError:
            print("Digite um valor numérico!")
            continue

        if (quantidade > 2000):
            print("Não aceitamos pedidos com essa quantidade de toras.\
                  Por favor, entre com a quantidade novamente")
            continue

        elif (quantidade <= 100):
            desconto = 0
            return quantidade, desconto

        elif (quantidade >= 100 and quantidade < 500):
            desconto = (4/100)
            return quantidade,desconto

        elif (quantidade >= 500 and quantidade < 1000):
            desconto = (9/100)
            return quantidade,desconto

        elif (quantidade >= 1000 and quantidade <= 2000):
            desconto = (16/100)
            return quantidade,desconto

#Função Transporte
def transporte():
    while True:
        print("Escolha o tipo de transporte: ")
        print("1 - Transporte Rodoviário - R$ 1000.00")
        print("2 - Transporte Ferroviário - R$ 2000.00")
        print("3 - Transporte Hidroviário - R$ 2500,00")
        try:
            frete = int(input(">> "))
        except ValueError:
            print("Escolha o tipo de transporte de 1 a 3")
            continue

        if (frete == 1):
            opcao_frete = 1000
            return opcao_frete

        elif (frete == 2):
            opcao_frete = 2000
            return opcao_frete

        elif (frete == 3):
            opcao_frete = 2500
            return opcao_frete

#programa principal
valor = escolha_tipo()
(quantidade, desconto) = qtd_toras()
opcao_frete = transporte()

total = ((valor * quantidade) * (1-desconto)) + opcao_frete
print(f"Total: R$ {total:.2f}")



