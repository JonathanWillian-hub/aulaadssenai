class Calculadora:
    def adicionar(self, a, b):
        return a+b
    def subtrair(self, a, b):
        return a-b
    def multipicar(self, a, b):
        return a*b
    def divisao(self, a, b):
        if b != 0:
            return a/b
        else:
            return "Erro: Digite um divisor maior que 0."
calc = Calculadora()
print(calc.adicionar(10,5))
print(calc.subtrair(10,5))
print(calc.multipicar(10,5))
print(calc.divisao(10,0))