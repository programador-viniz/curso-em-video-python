"""
Exercício 002: Ler o nome de uma pessoa e mostrar uma mensagem de boas-vindas
"""

from rich import print as rprint

nome = input('Digite seu nome: ').strip().title()

rprint(f'É um prazer te conhecer, {nome}!')
