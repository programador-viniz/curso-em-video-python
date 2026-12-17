"""
Exercício 003: Ler dois números e mostrar a soma entre eles
"""

from rich import print as rprint

num1 = int(input('\nDigite um valor: '))
num2 = int(input('\nDigite outro valor: '))

soma = num1 + num2

rprint(f'\n[bold green]A soma entre {num1} e {num2} é igual a [bold purple]{soma}\n')
