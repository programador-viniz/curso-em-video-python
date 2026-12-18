"""
Exercício 005: Ler um número e mostrar o seu sucessor e seu antecessor
"""

from rich import print as rprint

num = int(input('\nDigite um número: '))

antecessor = num - 1
sucessor = num + 1

rprint(
    f'\n[bold green]Analisando o valor, seu antecessor é '
    f'[bold purple]{antecessor}[/bold purple] '
    f'e o sucessor é [bold purple]{sucessor}[/bold purple]\n'
)
