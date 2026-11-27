print("SALÁRIOS DOS 3 PRIMEIROS MESES DO ANO")

meses = ("janeiro", "fevereiro", "março")

salarios = []

salario1 = input(f"\nQual o seu salário no mês de {meses[0]}? ")
salarios.append(salario1)

salario2 = input(f"\nQual o seu salário no mês de {meses[1]}? ")
salarios.append(salario2)

salario3 = input(f"\nQual o seu salário no mês de {meses[2]}? ")
salarios.append(salario3)


print("\nTODOS OS 3 SALÁRIOS")

for mes in meses:
    print(f"\n{meses[0]}: {salarios[0]}")
    break
for mes in meses:
    print(f"\n{meses[1]}: {salarios[1]}")
    break
for mes in meses:
    print(f"\n{meses[2]}: {salarios[2]}")
    break


print("\nMÉTRICA DE QUALIDADE DE SALÁRIO")

valores = float(salarios[0])
if valores >= 2000:
    print(f"\nValor: {valores} do mês de {meses[0]} -> Tá muito bom")
elif valores >= 1500:
    print(f"\nValor: {valores} do mês de {meses[0]} -> Tá quase bom")
else:
    print(f"\nValor: {valores} do mês de {meses[0]} -> Tá horrível isso")


valores = float(salarios[1])
if valores >= 2000:
    print(f"\nValor: {valores} do mês de {meses[1]} -> Tá muito bom")
elif valores >= 1500:
    print(f"\nValor: {valores} do mês de {meses[1]} -> Tá quase bom")
else:
    print(f"\nValor: {valores} do mês de {meses[1]} -> Tá horrível isso")


valores = float(salarios[2])
if valores >= 2000:
    print(f"\nValor: {valores} do mês de {meses[2]} -> Tá muito bom")
elif valores >= 1500:
    print(f"\nValor: {valores} do mês de {meses[2]} -> Tá quase bom")
else:
    print(f"\nValor: {valores} do mês de {meses[2]} -> Tá horrível isso")


def conta_media(conta1, conta2, conta3):
    return (float(conta1) + float(conta2) + float(conta3)) / 3


media_geral = conta_media(salarios[0], salarios[1], salarios[2])


while True:
    print("\n1 - Salário de janeiro")
    print("2 - Salário de fevereiro")
    print("3 - Salário de março")
    print("4 - Média geral")
    print("5 - Sair")

    opcao = int(input("\nEscolha uma opção: "))

    if opcao == 1:
        print(f"Salário do mês de {meses[0]}: {salarios[0]}")
    elif opcao == 2:
        print(f"Salário do mês de {meses[1]}: {salarios[1]}")
    elif opcao == 3:
        print(f"Salário do mês de {meses[2]}: {salarios[2]}")
    elif opcao == 4:
        print(f"\nMédia geral: {media_geral:.2f}")
    elif opcao == 5:
        print("\nOBRIGADO POR USAR NOSSA FERRAMENTA SALARIAL")
        break