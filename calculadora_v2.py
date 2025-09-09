saida = ''

def adicao(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Não foi possível realizar a divisão por 0"
    else:
        return a / b

def calculadora(num1, num2, operacao):
    resultado = None

    op = operacao.lower()

    if op in ["+", "adicao", "adição"]:
        resultado = adicao(num1, num2)
    elif op in ["-", "subtracao", "subtração"]:
        resultado = subtracao(num1, num2)
    elif op in ["*", "multiplicacao", "multiplicação"]:
        resultado = multiplicacao(num1, num2)
    elif op in ["/", "divisao", "divisão"]:
        resultado = divisao(num1, num2)
    else:
        resultado = "Operação inválida!"

    return resultado

while saida.lower() != 'n':
    # Entrada de dados
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    operacao = input("Digite a operação desejada (+, -, *, / ou o nome): ")

    resultado = calculadora(num1, num2, operacao)

    print("Resultado da operação:", resultado)

    saida = input("Deseja continuar? (S/N): ")