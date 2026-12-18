"""
Exercício 006: Ler um número e mostrar seu dobro, triplo e raiz quadrada
"""

from rich import print as rprint

num = int(input('Digite um número: '))

dobro = num * 2
triplo = num * 3
raiz_q = num ** (1/2)

rprint(f'[bold green]O dobro de {num} vale [bold purple]{dobro}[/bold purple]')
rprint(f'[bold green]O triplo de {num} vale [bold purple]{triplo}[/bold purple]')
rprint(f'[bold green]A raiz quadrada de {num} é igual a [bold purple]{raiz_q:.2f}[/bold purple]')
