# Construa um algoritmo que receba duas idades e mostre quando a primeira idade for maior, quando for 
# igual e quando for menor que a segunda idade. Mostrar as informações separadamente!

primeira_idade = float(input("Digite a sua idade: "))
segunda_idade = float(input("Digite a idade de outra pessoa: "))

if primeira_idade > segunda_idade:
    print("A primeira idade", "{:.0f}".format(primeira_idade),"anos, é maior que a segunda idade", "{:.0f}".format(segunda_idade),"anos!")
elif primeira_idade < segunda_idade:
    print("A primeira idade", "{:.0f}".format(primeira_idade),"anos, é menor que a segunda idade", "{:.0f}".format(segunda_idade),"anos!")
else:
    print("A primeira idade", "{:.0f}".format(primeira_idade),"anos, é igual a segunda idade", "{:.0f}".format(segunda_idade),"anos!")
   