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

## Nome e ordem das imagens

Para o PDF sair na ordem esperada, coloque as imagens dentro da pasta configurada em `images_dir` e use nomes com numeracao no arquivo, por exemplo:

```text
001.jpg
002.jpg
003.jpg
```

Regras usadas pelo script:

- ele procura o primeiro numero encontrado no nome do arquivo
- arquivos com numero aparecem primeiro no PDF
- a ordem das paginas segue esse numero em ordem crescente
- arquivos sem numero vao para o final, em ordem alfabetica

Exemplos:

- `1.jpg`, `2.jpg`, `10.jpg`
- `pagina_01.png`, `pagina_02.png`, `pagina_03.png`
- `scan_001.jpeg`, `scan_002.jpeg`

Se voce quer evitar ambiguidade, prefira nomes com zeros a esquerda, como `001`, `002`, `003`.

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
