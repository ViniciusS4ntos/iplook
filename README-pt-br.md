# iplook

[EN](README.md)

Ferramenta CLI simples em Python, sem dependências externas, para descobrir endereços IP a partir de uma URL ou domínio.

## Instalação

Clone o repositório e instale o pacote:

```bash
git clone https://github.com/viniciuss4ntos/iplook.git
cd iplook
pip install .
```

Se o seu sistema aplicar o PEP 668 (`externally-managed-environment`), você pode usar o `pipx` ou um ambiente virtual:

```bash
pipx install .
```

## Uso

Informe a URL ou o domínio alvo usando a flag `-u` ou `--url`:

```bash
iplook -u https://exemplo.com
```

Você também pode passar apenas o domínio, caminhos ou portas:

```bash
iplook -u exemplo.com
iplook -u https://exemplo.com/algum/caminho
```

## Exemplo de saída

```text
Alvo: exemplo.com
93.184.216.34
```