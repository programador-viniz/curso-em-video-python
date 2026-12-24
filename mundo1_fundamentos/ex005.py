"""
Exercício 005: Ler um número inteiro e mostrar o seu antecessor e seu sucessor
"""

from rich import print as rprint

num = int(input('\nDigite um número: '))

antecessor = num - 1
sucessor = num + 2

rprint(f'\n[bold green]Analisando o valor [bold purple]{num}[/bold purple] '
       f'seu antecessor é [bold purple]{antecessor}[/bold purple] '
       f'e o sucessor é [bold purple]{sucessor}\n'
)
