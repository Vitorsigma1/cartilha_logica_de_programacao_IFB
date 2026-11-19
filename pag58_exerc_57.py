# Construa um algoritmo que receba duas idades e mostre quando a primeira idade
# for maior, quando for igual e quando for menor que a segunda idade.
# Mostre as informações separadamente!

primeira_idade = float(input("Digite a sua idade: "))
segunda_idade = float(input("Digite a idade de outra pessoa: "))

if primeira_idade > segunda_idade:
    print(f"A primeira idade {primeira_idade:.0f} anos, é maior que a segunda idade {segunda_idade:.0f} anos!")
elif primeira_idade < segunda_idade:
    print(f"A primeira idade {primeira_idade:.0f} anos é menor que a segunda idade {segunda_idade:.0f} anos!")
else:
    print(f"A primeira idade {primeira_idade:.0f} anos é igual a segunda idade {segunda_idade:.0f} anos!")
    
