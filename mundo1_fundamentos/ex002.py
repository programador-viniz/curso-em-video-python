"""
Exercício 002: Ler o nome de uma pessoa e mostrar uma mensagem de boas-vindas
"""

from rich import print as rprint

nome = input('\nDigite seu nome: ').strip().title()

rprint(f'\n[bold green]É um prazer te conhecer, [bold purple]{nome}!\n')
