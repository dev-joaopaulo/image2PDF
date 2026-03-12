from __future__ import annotations

import argparse
import re
import sys
from typing import Any
from pathlib import Path

SUPPORTED_SUFFIXES = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}
DEFAULT_CONFIG_PATH = Path(__file__).resolve().with_name("config.yaml")


def _require_pillow():
    try:
        from PIL import Image
    except ModuleNotFoundError as exc:
        if exc.name == "PIL":
            print(
                "Erro: biblioteca Pillow nao instalada. "
                "Instale com: python -m pip install Pillow",
                file=sys.stderr,
            )
            raise SystemExit(1) from exc
        raise
    return Image


def _require_yaml():
    try:
        import yaml
    except ModuleNotFoundError as exc:
        if exc.name == "yaml":
            print(
                "Erro: biblioteca PyYAML nao instalada. "
                "Instale com: python -m pip install PyYAML",
                file=sys.stderr,
            )
            raise SystemExit(1) from exc
        raise
    return yaml


def _extract_number(path: Path) -> int | None:
    match = re.search(r"\d+", path.stem)
    if not match:
        return None
    return int(match.group())


def _sort_key(path: Path) -> tuple[int, int, str]:
    number = _extract_number(path)
    if number is None:
        return (1, sys.maxsize, path.stem.lower())
    return (0, number, path.stem.lower())


def _collect_images(images_dir: Path) -> list[Path]:
    if not images_dir.exists():
        raise FileNotFoundError(f"Pasta nao encontrada: {images_dir}")

    candidates = [
        p
        for p in images_dir.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES
    ]
    return sorted(candidates, key=_sort_key)


def _parse_quality(value: Any) -> int:
    try:
        quality = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("A qualidade precisa ser um inteiro.") from exc

    if not 1 <= quality <= 100:
        raise ValueError("A qualidade precisa estar entre 1 e 100.")

    return quality


def _resize_for_quality(image, quality: int, Image):
    if quality == 100:
        return image

    scale = quality / 100
    width = max(1, int(image.width * scale))
    height = max(1, int(image.height * scale))
    if (width, height) == image.size:
        return image

    resampling = getattr(getattr(Image, "Resampling", Image), "LANCZOS")
    resized = image.resize((width, height), resampling)
    image.close()
    return resized


def _prepare_image(path: Path, quality: int):
    Image = _require_pillow()
    with Image.open(path) as raw_image:
        image = raw_image.convert("RGB")
    return _resize_for_quality(image, quality, Image)


def _convert_to_pdf(images: list[Path], output: Path, quality: int) -> None:
    if not images:
        raise ValueError("Nenhuma imagem encontrada.")

    prepared_images = [_prepare_image(path, quality) for path in images]
    first = prepared_images[0]
    rest = prepared_images[1:]
    try:
        first.save(output, save_all=True, append_images=rest)
    finally:
        for image in prepared_images:
            image.close()


def _load_config(config_path: Path) -> dict[str, Any]:
    if not config_path.exists():
        raise FileNotFoundError(f"Arquivo de configuracao nao encontrado: {config_path}")

    yaml = _require_yaml()
    with config_path.open("r", encoding="utf-8") as config_file:
        data = yaml.safe_load(config_file) or {}

    if not isinstance(data, dict):
        raise ValueError("O config.yaml precisa conter chaves YAML no topo do arquivo.")

    return data


def _normalize_path(value: Any, base_dir: Path, field_name: str) -> Path:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"O campo '{field_name}' precisa ser um texto nao vazio.")

    path = Path(value)
    if not path.is_absolute():
        path = base_dir / path
    return path


def _read_settings(config_path: Path) -> tuple[Path, Path, int]:
    config = _load_config(config_path)
    base_dir = config_path.parent

    images_dir = _normalize_path(config.get("images_dir", "images"), base_dir, "images_dir")
    output = _normalize_path(config.get("output", "images.pdf"), base_dir, "output")
    quality = _parse_quality(config.get("quality", 100))
    return images_dir, output, quality


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gera um PDF a partir das imagens usando um arquivo YAML."
    )
    parser.add_argument(
        "--config",
        default=DEFAULT_CONFIG_PATH.name,
        help="Arquivo YAML de configuracao (padrao: config.yaml).",
    )
    args = parser.parse_args()

    config_path = Path(args.config)
    if not config_path.is_absolute():
        config_path = DEFAULT_CONFIG_PATH.parent / config_path

    try:
        images_dir, output, quality = _read_settings(config_path)
        images = _collect_images(images_dir)
        _convert_to_pdf(images, output, quality)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 1

    print(f"PDF gerado: {output} (qualidade: {quality}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
