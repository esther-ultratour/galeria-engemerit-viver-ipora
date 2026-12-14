"""build_assets.py — gera assets/web/ a partir dos originais entregues em assets/.

  assets/web/<destino>.webp              imagem do lightbox
  assets/web/miniaturas/<destino>.webp   miniatura da grade
  assets/web/video/                      video comprimido (1080p e 720p) + capa

O de-para (original -> nome publicado) fica em `assets-map.tsv` (TAB).
Plantas em PNG com transparencia mantem o canal alfa (WebP com alfa).

Uso:  py build_assets.py          # so o que falta
      py build_assets.py --force  # tudo
Requisitos: Pillow (pip install pillow) e ffmpeg no PATH (video).
"""
import subprocess
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'assets'
OUT = SRC / 'web'
FORCE = '--force' in sys.argv
Image.MAX_IMAGE_PIXELS = None

POSTER_AT = '89'   # segundo do video usado como capa


def fresh(src, dst):
    return not FORCE and dst.exists() and dst.stat().st_mtime > src.stat().st_mtime


def fit(im, longest):
    w, h = im.size
    k = min(1.0, longest / max(w, h))
    return im if k == 1 else im.resize((round(w * k), round(h * k)), Image.LANCZOS)


def trim(im):
    """Recorta na caixa do que nao e transparente."""
    box = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    return im.crop(box) if box else im


def save(im, path, quality):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, 'WEBP', quality=quality, method=6)


def images():
    done = skipped = 0
    for line in (ROOT / 'assets-map.tsv').read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        rel, dst = line.split('\t')
        src = SRC / rel
        full, thumb = OUT / f'{dst}.webp', OUT / 'miniaturas' / f'{dst}.webp'
        if not src.exists():
            print(f'  falta: {rel}')
            continue
        plan = dst.startswith('plantas/')
        flat = OUT / f'{dst}-h.webp'   # planta deitada (girada 90 graus)
        if fresh(src, full) and fresh(src, thumb) and (not plan or fresh(src, flat)):
            skipped += 1
            continue
        im = Image.open(src)
        if plan:
            im = trim(im.convert('RGBA'))
            save(im, full, 90)
            save(im.transpose(Image.ROTATE_90), flat, 90)
            save(fit(im, 900), thumb, 80)
        else:
            im = im.convert('RGB')
            big = dst.startswith('implantacao/')   # numeros dos lotes precisam de nitidez
            save(fit(im, 3000 if big else 2200), full, 92 if big else 84)
            save(fit(im, 1600 if big else 900), thumb, 80)
        done += 1
        w, h = Image.open(full).size
        print(f'  {dst}  {w}x{h}')
    print(f'Imagens: {done} geradas, {skipped} ja atualizadas.')


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def video():
    # busca por extensao: o acento no nome do arquivo pode vir decomposto (NFD)
    src = next((SRC / 'video').glob('*.mp4'), None)
    if not src:
        print('  falta: video/*.mp4')
        return
    out = OUT / 'video'
    out.mkdir(parents=True, exist_ok=True)
    for name, scale, crf, rate in (('viver-ipora-1080', 1080, '23', 5000), ('viver-ipora-720', 720, '24', 2500)):
        dst = out / f'{name}.mp4'
        if fresh(src, dst):
            continue
        ffmpeg('-i', str(src), '-vf', f'scale=-2:{scale}',
               '-c:v', 'libx264', '-preset', 'slow', '-crf', crf,
               '-maxrate', f'{rate}k', '-bufsize', f'{rate * 2}k',
               '-profile:v', 'high', '-pix_fmt', 'yuv420p',
               '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', str(dst))
        print(f'  video/{dst.name}  {dst.stat().st_size / 1e6:.0f} MB')
    poster = out / 'capa.webp'
    if not fresh(src, poster):
        ffmpeg('-ss', POSTER_AT, '-i', str(src), '-frames:v', '1', '-quality', '86', str(poster))
        print('  video/capa.webp')


images()
video()
