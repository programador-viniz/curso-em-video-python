"""
Exercício 004: Ler algo pelo teclado e mostrar o seu tipo primitivo e todas as informações possíveis sobre ele
"""

from rich import print as rprint

a = input('\nDigite algo: ')

rprint(f'\n[bold green]O tipo primitivo desse valor é [bold purple]{(type(a))}')
rprint(f'\n[bold green]Só tem espaços? [bold purple]{a.isspace()}')
rprint(f'\n[bold green]É um número? [bold purple]{a.isnumeric()}')
rprint(f'\n[bold green]É alfabético? [bold purple]{a.isalpha()}')
rprint(f'\n[bold green]É alfanumérico? [bold purple]{a.isalnum()}')
rprint(f'\n[bold green]Está em maiúsculas? [bold purple]{a.isupper()}')
rprint(f'\n[bold green]Está em minúsculas? [bold purple]{a.islower()}')
rprint(f'\n[bold green]Está capitalizada? [bold purple]{a.istitle()}\n')
