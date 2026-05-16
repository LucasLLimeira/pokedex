"""
Projeto Pokedex (CLI)

Instrucoes de execucao:
1. Abra o terminal na pasta do projeto.
2. Execute: python main.py

Dependencias:
- Nenhuma dependencia externa. Usa apenas a biblioteca padrao do Python.

Observacao:
- Os dados sao persistidos no arquivo "pokedex_data.json" na mesma pasta deste script.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


DATA_FILE = Path(__file__).with_name("pokedex_data.json")


def normalizar_nome(nome: str) -> str:
	"""Normaliza nome para comparacoes sem diferenciar caixa e espacos extras."""
	return " ".join(nome.strip().split()).casefold()


def ler_texto_nao_vazio(mensagem: str, campo: str) -> str:
	while True:
		valor = " ".join(input(mensagem).strip().split())
		if valor:
			return valor
		print(f"Erro: o campo '{campo}' nao pode ficar vazio.")


def ler_inteiro(mensagem: str, minimo: int | None = None, maximo: int | None = None) -> int:
	while True:
		entrada = input(mensagem).strip()
		try:
			valor = int(entrada)
		except ValueError:
			print("Erro: digite um numero inteiro valido.")
			continue

		if minimo is not None and valor < minimo:
			print(f"Erro: o valor deve ser maior ou igual a {minimo}.")
			continue
		if maximo is not None and valor > maximo:
			print(f"Erro: o valor deve ser menor ou igual a {maximo}.")
			continue
		return valor


def carregar_dados() -> tuple[dict[str, dict], list[dict]]:
	if not DATA_FILE.exists():
		return {}, []

	try:
		with DATA_FILE.open("r", encoding="utf-8") as arquivo:
			dados = json.load(arquivo)
	except (json.JSONDecodeError, OSError):
		print("Aviso: nao foi possivel ler o arquivo de dados. Iniciando com base vazia.")
		return {}, []

	pokemons = dados.get("pokemons", {})
	historico = dados.get("historico", [])

	if not isinstance(pokemons, dict) or not isinstance(historico, list):
		print("Aviso: estrutura de dados invalida no arquivo. Iniciando com base vazia.")
		return {}, []

	# Garante retrocompatibilidade dos registros salvos com versoes anteriores.
	for chave, pokemon in pokemons.items():
		if not isinstance(pokemon, dict):
			pokemons[chave] = {
				"nome": str(chave),
				"tipo": "Desconhecido",
				"nivel": 1,
				"capturas": 0,
			}
			continue

		pokemon.setdefault("nome", str(chave))
		pokemon.setdefault("tipo", "Desconhecido")
		pokemon.setdefault("nivel", 1)
		pokemon.setdefault("capturas", 0)

		if not isinstance(pokemon["capturas"], int) or pokemon["capturas"] < 0:
			pokemon["capturas"] = 0
		if not isinstance(pokemon["nivel"], int) or pokemon["nivel"] < 1:
			pokemon["nivel"] = 1
		elif pokemon["nivel"] > 100:
			pokemon["nivel"] = 100

	return pokemons, historico


def salvar_dados(pokemons: dict[str, dict], historico: list[dict]) -> None:
	dados = {"pokemons": pokemons, "historico": historico}
	with DATA_FILE.open("w", encoding="utf-8") as arquivo:
		json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def adicionar_pokemon(pokemons: dict[str, dict]) -> bool:
	nome = ler_texto_nao_vazio("Nome do Pokemon: ", "nome")
	chave = normalizar_nome(nome)

	if chave in pokemons:
		print("Erro: este Pokemon ja esta cadastrado.")
		return False

	tipo = ler_texto_nao_vazio("Tipo do Pokemon: ", "tipo")
	nivel = ler_inteiro("Nivel do Pokemon (1-100): ", minimo=1, maximo=100)

	pokemons[chave] = {
		"nome": nome,
		"tipo": tipo,
		"nivel": nivel,
		"capturas": 0,
	}

	print(f"Pokemon '{nome}' adicionado com sucesso.")
	return True


def listar_pokemons(pokemons: dict[str, dict]) -> None:
	if not pokemons:
		print("Nenhum Pokemon cadastrado.")
		return

	print("\n=== Pokemon Cadastrados ===")
	ordenados = sorted(pokemons.values(), key=lambda pokemon: pokemon["nome"].casefold())
	for pokemon in ordenados:
		print(f"{pokemon['nome']} - {pokemon['tipo']} - {pokemon['nivel']} - Capturas: {pokemon['capturas']}")


def remover_pokemon(pokemons: dict[str, dict]) -> bool:
	nome = ler_texto_nao_vazio("Nome do Pokemon a remover: ", "nome")
	chave = normalizar_nome(nome)

	if chave not in pokemons:
		print("Erro: Pokemon nao encontrado.")
		return False

	nome_exibicao = pokemons[chave]["nome"]
	del pokemons[chave]
	print(f"Pokemon '{nome_exibicao}' removido com sucesso.")
	return True


def atualizar_nivel_pokemon(pokemons: dict[str, dict]) -> bool:
	nome = ler_texto_nao_vazio("Nome do Pokemon: ", "nome")
	chave = normalizar_nome(nome)

	if chave not in pokemons:
		print("Erro: Pokemon nao encontrado.")
		return False

	novo_nivel = ler_inteiro("Novo nivel (1-100): ", minimo=1, maximo=100)
	pokemons[chave]["nivel"] = novo_nivel
	print(f"Nivel de '{pokemons[chave]['nome']}' atualizado para {novo_nivel}.")
	return True


def registrar_captura(pokemons: dict[str, dict], historico: list[dict]) -> bool:
	nome = ler_texto_nao_vazio("Nome do Pokemon capturado: ", "nome")
	chave = normalizar_nome(nome)

	if chave not in pokemons:
		print("Erro: Pokemon nao encontrado.")
		return False

	quantidade = ler_inteiro("Quantidade capturada (>= 1): ", minimo=1)
	pokemons[chave]["capturas"] += quantidade

	evento = {
		"nome": pokemons[chave]["nome"],
		"quantidade": quantidade,
		"horario": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
	}
	historico.append(evento)

	print(
		"Captura registrada: "
		f"{evento['nome']} (+{quantidade}). "
		f"Total capturado: {pokemons[chave]['capturas']}."
	)
	return True


def exibir_historico_capturas(historico: list[dict]) -> None:
	if not historico:
		print("Nenhuma captura registrada ate o momento.")
		return

	print("\n=== Historico de Capturas ===")
	for indice, evento in enumerate(historico, start=1):
		print(f"{indice}. {evento['nome']} - {evento['quantidade']} - {evento['horario']}")


def exibir_menu() -> None:
	print("\n=== Pokedex ===")
	print("1. Adicionar Pokemon")
	print("2. Listar Pokemon")
	print("3. Remover Pokemon")
	print("4. Atualizar nivel do Pokemon")
	print("5. Registrar captura de Pokemon")
	print("6. Exibir historico de capturas")
	print("7. Sair")


def main() -> None:
	pokemons, historico = carregar_dados()

	while True:
		exibir_menu()
		opcao = input("Escolha uma opcao: ").strip()

		if opcao == "1":
			if adicionar_pokemon(pokemons):
				salvar_dados(pokemons, historico)
		elif opcao == "2":
			listar_pokemons(pokemons)
		elif opcao == "3":
			if remover_pokemon(pokemons):
				salvar_dados(pokemons, historico)
		elif opcao == "4":
			if atualizar_nivel_pokemon(pokemons):
				salvar_dados(pokemons, historico)
		elif opcao == "5":
			if registrar_captura(pokemons, historico):
				salvar_dados(pokemons, historico)
		elif opcao == "6":
			exibir_historico_capturas(historico)
		elif opcao == "7":
			print("Encerrando o programa. Ate logo!")
			break
		else:
			print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
	main()
