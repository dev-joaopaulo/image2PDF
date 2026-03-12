# image2PDF

Converte uma pasta de imagens em um PDF, usando um arquivo YAML para configurar entrada, saida e qualidade.

## Requisitos

- Python 3.11 ou superior
- Dependencias listadas em `requirements.txt`

## Instalacao

```powershell
python -m pip install -r requirements.txt
```

## Configuracao

Edite o arquivo `config.yaml`:

```yaml
images_dir: images
output: images.pdf
quality: 80
```

Campos:

- `images_dir`: pasta com as imagens de entrada
- `output`: nome ou caminho do PDF gerado
- `quality`: valor entre `1` e `100`

Observacoes sobre `quality`:

- `100` preserva a resolucao original
- valores menores reduzem a resolucao das paginas
- valores menores tendem a gerar PDFs menores

## Como usar

Depois de ajustar o `config.yaml`, execute:

```powershell
python image2PDF.py
```

Opcionalmente, voce pode usar outro arquivo de configuracao:

```powershell
python image2PDF.py --config outro_config.yaml
```

## Formatos suportados

O script aceita arquivos com estas extensoes:

- `.png`
- `.jpg`
- `.jpeg`
- `.bmp`
- `.tif`
- `.tiff`
- `.webp`

## Estrutura esperada

```text
image2PDF/
|- config.yaml
|- image2PDF.py
|- requirements.txt
`- images/
```

## Git

O projeto inclui um `.gitignore` para evitar o versionamento de:

- imagens de entrada
- PDFs gerados
- cache do Python
