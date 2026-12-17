# Rollem — reimplementação em Python

Reimplementação independente do bot de dados Rollem para Discord, feita em Python. A partir da análise do comportamento da versão original, o sistema de rolagem foi reproduzido e ganhou alguns extras, como rolagens repetidas, rótulos e resultados direcionados.

## Funcionalidades

- Rolagem de dados de qualquer tipo (`d4`, `d6`, `d8`, `d10`, `d12`, `d20`, `d100`...).
- Vários dados na mesma rolagem (`3d8`) e modificadores (`1d20+5`, `2d6-1`).
- Repetição de uma mesma rolagem (`3#1d20`).
- Rótulo opcional depois da expressão (`2d6+2 dano`).
- Vários resultados em uma única mensagem.
- Resultados extremos (1 e o valor máximo do dado) aparecem em negrito.
- Comando de barra `/rollem` com instruções.
- Direcionamento de resultados para você, para outro membro, para um cargo ou para o próximo amigo, com o comando `.set` (veja abaixo).

## Sintaxe

```
[qtd]#[qtd]d[lados][+/-mod] [rótulo]
```

| Exemplo | O que faz |
|---|---|
| `1d20` | Um dado de 20 lados |
| `3d8` | Três dados de 8 lados |
| `1d20+5` | Um d20 com +5 |
| `2d6-1` | Dois d6 com -1 |
| `3#1d20` | Rola 1d20 três vezes |
| `2d6+2 dano` | Rola e mostra o rótulo `dano` |

Limites: até 100 dados por rolagem, até 20 repetições e dados com no mínimo 2 lados. Expressões fora desses limites são ignoradas.

## Comando `.set`

O `.set` pré-configura o resultado da próxima rolagem de um alvo. A mensagem do comando é apagada quando possível.

| Comando | Efeito |
|---|---|
| `.set 20` | Total da sua próxima rolagem vira 20 (qualquer dado) |
| `.set d20 20` | Sua próxima rolagem de d20 vira 20 |
| `.set amigo 1` | A próxima rolagem de qualquer outra pessoa |
| `.set @Usuario 20` | A próxima rolagem do usuário marcado |
| `.set @Cargo 20` | A próxima rolagem de quem tem o cargo marcado |
| `.set off` | Desativa tudo |

Quando a quantidade de dados é informada, dá para passar um valor para cada dado: `.set d6 4 5 6` deixa os próximos `3d6` com 4, 5 e 6. A configuração vale para a primeira rolagem que se encaixar nas condições e é removida depois de usada.

## Requisitos

- Python 3.10 ou superior
- Um bot criado no [Discord Developer Portal](https://discord.com/developers/applications) com a permissão de leitura de mensagens (Message Content Intent) ativada

## Como executar

```bash
git clone https://github.com/Vinicius-gcr/rollem-discord-reimplementation.git
cd rollem-discord-reimplementation
pip install -r requirements.txt
```

Defina o token do bot na variável de ambiente `DISCORD_TOKEN`:

Linux/macOS:

```bash
export DISCORD_TOKEN="seu_token_aqui"
python main.py
```

Windows (PowerShell):

```powershell
$env:DISCORD_TOKEN="seu_token_aqui"
python main.py
```

## Estrutura

```
main.py            # interpretação das expressões, rolagem e resposta no Discord
requirements.txt   # dependências
```

## Aviso

Projeto independente, feito para estudo e prática de Python, lógica de programação e integração com a API do Discord. Não é oficial e não tem vínculo com os desenvolvedores do Rollem original.
