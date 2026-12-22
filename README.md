# Image Converter

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Pillow](https://img.shields.io/badge/Pillow-12.3.0-green) ![License](https://img.shields.io/badge/License-MIT-yellow)

Conversor de imagens em lote via terminal, desenvolvido em Python para transformar arquivos PNG, JPG e WebP sem alterar os originais.

## Funcionalidades

- Conversão de imagens de uma pasta para PNG, JPG ou WebP.
- Preservação da transparência em PNG e WebP; fundo branco em JPG.
- Proteção contra sobrescrita e tratamento de arquivos inválidos.
- Resumo de conversões e falhas no terminal.

A conversão não percorre subpastas. Imagens animadas são convertidas apenas no primeiro quadro. Arquivos com nomes de saída coincidentes não são sobrescritos.

## Tecnologias

Python 3.10+, Pillow, argparse, pathlib e unittest.

## Execução

No terminal, dentro da pasta do projeto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python converter.py "imagens" "convertidas" --formato webp
```

Substitua os caminhos pelas pastas desejadas. A pasta de destino é criada automaticamente. Os formatos aceitos em `--formato` são `png`, `jpg` e `webp`.

Em Linux/macOS, ative o ambiente com `source .venv/bin/activate`.

## Testes

```bash
python -m unittest discover -s tests -v
```

## Estrutura

```text
converter.py          # Conversão e interface de terminal
requirements.txt      # Dependência
tests/               # Testes automatizados
README.md
LICENSE
.gitignore
```

## Licença

MIT — consulte [LICENSE](LICENSE).
