"""
Exercício 004: Ler algo pelo teclado e mostrar o seu tipo primitivo e todas as informações possíveis sobre ele
"""

from rich import print as rprint

a = input('\nDigite algo: ')

rprint(f'\n[bold green]O tipo primitivo desse valor é [bold purple]{(type(a))}[/bold purple]')
rprint(f'[bold green]Só tem espaços? [bold purple]{a.isspace()}[/bold purple]')
rprint(f'[bold green]É um número? [bold purple]{a.isnumeric()}[/bold purple]')
rprint(f'[bold green]É alfabético? [bold purple]{a.isalpha()}[/bold purple]')
rprint(f'[bold green]É alfanumérico? [bold purple]{a.isalnum()}[/bold purple]')
rprint(f'[bold green]Está em maiúsculas? [bold purple]{a.isupper()}[/bold purple]')
rprint(f'[bold green]Está em minúsculas? [bold purple]{a.islower()}[/bold purple]')
rprint(f'[bold green]Está capitalizada? [bold purple]{a.istitle()}[/bold purple]\n')
