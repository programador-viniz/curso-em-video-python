"""
Exercício 006: Ler as duas notas de um aluno, calcular e mostrar a sua média
"""

from rich import print as rprint

notas = []

for i in range(2):
    nota = float(input(f'\n{i+1}ª nota do aluno: '))
    notas.append(nota)

media = sum(notas) / 2

rprint(f'\n[bold green]A média entre {notas[0]} e {notas[1]} é igual a [bold purple]{media:.2f}[/bold purple]')
