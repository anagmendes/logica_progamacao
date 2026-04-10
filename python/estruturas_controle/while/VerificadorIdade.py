idade = (float(input("Digite a sua idade: ")))
while idade <= 0 or idade > 120:
    print("Idade inválida. Por favor, digite uma idade entre 0 e 120.")
    idade = (float(input("Digite a sua idade: ")))
if idade < 18:
    print("Você é menor de idade.")
else:   
    print("Você é maior de idade.") 