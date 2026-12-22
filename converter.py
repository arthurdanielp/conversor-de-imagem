"""Conversor de imagens em lote."""
import argparse
from pathlib import Path

from PIL import Image, ImageOps

FORMATS = {'png': 'PNG', 'jpg': 'JPEG', 'webp': 'WEBP'}
EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp'}


def convert(source: Path, destination: Path, target: str) -> None:
    if target not in FORMATS:
        raise ValueError('Formato de destino invalido.')
    with Image.open(source) as original:
        if original.format not in FORMATS.values():
            raise ValueError('Formato de origem nao suportado.')
        image = ImageOps.exif_transpose(original)
        if target == 'jpg':
            rgba = image.convert('RGBA')
            background = Image.new('RGB', rgba.size, 'white')
            background.paste(rgba, mask=rgba.getchannel('A'))
            image = background
        else:
            image = image.convert('RGBA' if 'A' in image.getbands() or 'transparency' in image.info else 'RGB')
        created = False
        try:
            with destination.open('xb') as output:
                created = True
                image.save(output, format=FORMATS[target])
        except Exception:
            if created:
                destination.unlink(missing_ok=True)
            raise


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Converte imagens em lote (PNG, JPG, WebP).')
    parser.add_argument('origem', type=Path, help='Pasta de imagens')
    parser.add_argument('destino', type=Path, help='Pasta de saida')
    parser.add_argument('--formato', required=True, choices=FORMATS)
    args = parser.parse_args(argv)
    try:
        if not args.origem.is_dir():
            raise ValueError('A pasta de origem nao existe.')
        if args.origem.resolve() == args.destino.resolve():
            raise ValueError('Use uma pasta de destino diferente da origem.')
        files = sorted(p for p in args.origem.iterdir() if p.is_file() and p.suffix.lower() in EXTENSIONS)
        if not files:
            raise ValueError('Nenhuma imagem compativel encontrada.')
        args.destino.mkdir(parents=True, exist_ok=True)
    except (OSError, ValueError) as error:
        print(f'Erro: {error}')
        return 1
    success = 0
    for source in files:
        destination = args.destino / f'{source.stem}.{args.formato}'
        try:
            convert(source, destination, args.formato)
            print(f'[OK] {source.name} -> {destination.name}')
            success += 1
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            print(f'[ERRO] {source.name}: {error}')
    print(f'Concluido: {success} convertida(s), {len(files) - success} falha(s).')
    return int(success != len(files))


if __name__ == '__main__':
    raise SystemExit(main())
