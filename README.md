# Pokedex CLI

Aplicacao de terminal em Python para gerenciar uma Pokedex com cadastro, listagem, atualizacao e historico de capturas.

## Requisitos

- Python 3.10 ou superior
- Nenhuma dependencia externa

## Como executar

1. Abra um terminal na pasta do projeto.
2. Execute:

```bash
python main.py
```

## Funcionalidades

1. Adicionar Pokemon
- Informa nome, tipo e nivel (entre 1 e 100).
- Bloqueia duplicidade por nome (comparacao sem diferenciar maiusculas/minusculas e ignorando espacos extras).

2. Listar Pokemon
- Exibe em ordem alfabetica.
- Formato atual:

```text
nome - tipo - nivel - Capturas: quantidade
```

3. Remover Pokemon
- Remove pelo nome.
- Mostra erro quando o Pokemon nao existe.

4. Atualizar nivel do Pokemon
- Atualiza para um novo nivel entre 1 e 100.
- Mostra erro quando o Pokemon nao existe.

5. Registrar captura de Pokemon
- Recebe a quantidade capturada (inteiro >= 1).
- Soma no total de capturas do Pokemon.
- Registra evento no historico com nome, quantidade e horario.

6. Exibir historico de capturas
- Mostra todos os eventos registrados em ordem de insercao.
- Formato de cada item:

```text
indice. nome - quantidade - horario
```

7. Sair
- Encerra o programa.

## Persistencia de dados

Os dados sao salvos automaticamente em `pokedex_data.json` na raiz do projeto, sempre que uma operacao altera o estado (adicionar, remover, atualizar nivel, registrar captura).

Estrutura esperada do arquivo:

```json
{
  "pokemons": {
    "pikachu": {
      "nome": "Pikachu",
      "tipo": "Eletrico",
      "nivel": 15,
      "capturas": 6
    }
  },
  "historico": [
    {
      "nome": "Pikachu",
      "quantidade": 6,
      "horario": "2026-05-16 10:00:00"
    }
  ]
}
```

## Observacoes

- O programa tenta manter compatibilidade com dados antigos, preenchendo campos ausentes com valores padrao.
- Todas as mensagens da interface estao em portugues.
