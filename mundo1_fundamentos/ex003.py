"""
Exercício 003: Ler dois números e mostrar a soma entre eles
"""

from rich import print as rprint

num1 = int(input('\nDigite um valor: '))
num2 = int(input('Digite outro valor: '))

soma = num1 + num2

rprint(f'\n[bold green]A soma entre [bold purple]{num1}[/bold purple] e '
       f'[bold purple]{num2}[/bold purple] '
       f'é igual a [bold purple]{soma}[/bold purple]\n'
)
