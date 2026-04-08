#print de mensagem de boas vindas
print("Bem vindo ao Sistema da Cristiane Santos da Cunha")

#implantar o input do valorBase do plano e da idade do cliente
valorBase = float(input("Qual o valor base do plano de saúde?"))
idade = int(input("Qual a idade do cliente?"))

#implantação do valorMensal e uso de if, else e elif
if(idade >= 0 and idade < 19):
    valorMensal = valorBase * (100/100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

elif(idade >= 19 and idade < 29):
    valorMensal = valorBase * (150/100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

elif (idade >= 29 and idade < 39):
    valorMensal = valorBase * (225 / 100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

elif (idade >= 39 and idade < 49):
    valorMensal = valorBase * (240 / 100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

elif (idade >= 49 and idade < 59):
    valorMensal = valorBase * (350 / 100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

elif (idade >= 59):
    valorMensal = valorBase * (600 / 100)
    print(f"O valor mensal do plano de saúde é de: {valorMensal:.2f}")

else:
    print("Encerrando o programa")








