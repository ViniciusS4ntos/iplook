# iplook

[PT-BR](README-pt-br.md)

A simple, zero-dependency Python CLI tool to resolve IP addresses from a URL or domain name.

## Installation

Clone the repository and install the package:

```bash
git clone https://github.com/viniciuss4ntos/iplook.git
cd iplook
pip install .
```

If your system enforces PEP 668 (`externally-managed-environment`), you can use `pipx` or a virtual environment:

```bash
pipx install .
```

## Usage

Pass a target URL or domain using the `-u` or `--url` flag:

```bash
iplook -u https://example.com
```

You can also pass bare domains, paths, or ports:

```bash
iplook -u example.com
iplook -u https://example.com/some/path
```

## Example Output

```text
Alvo: example.com
93.184.216.34
```