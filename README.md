# Galeria — Viver Iporá (Engemerit)

Galeria de imagens, plantas e vídeo para injeção via script no 3DVista, hospedada no AWS S3.
**Paleta:** `#59B147` · `#107F81` · `#0C7533` · `#E7EAEC` · `#BDD5EB`.
**Tipografia:** Poppins, via Google Fonts.

## URLs de produção

Base: `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/Engemerit/ferramentas/galeria/`
(`index.html` · `inject.js`) — S3: `s3://skylineip/Tour Virtual/Engemerit/ferramentas/galeria/`

## Estrutura

```
index.html          galeria (?mode=imagens | plantas | video | all)
inject.js           loader para o 3DVista
transition-logo.js  transição de cena com o ícone: animateTransitionLogo(1|0)
deploy.ps1          deploy para o S3
build_assets.py     gera assets/web/ (WebP + MP4) a partir dos originais (Pillow + ffmpeg)
assets-map.tsv      original → nome publicado
assets/brand/       logo.svg · bg.svg
assets/web/         o que é publicado (imagens, miniaturas/, video/)
assets/{externas,internas,implantacao,plantas,video}/   originais, FORA do git e do deploy
```

## Conteúdo

| Modo | Categorias |
|------|-----------|
| video | Vídeo conceito (1080p; 720p em telas pequenas) |
| imagens | Externas (8) · Internas (16) |
| plantas | Implantação · Plantas (2 padrões + 14 opções de ampliação) |

## Acrescentar imagens

Original em `assets/` → linha em `assets-map.tsv` → `py build_assets.py` →
item em `ITEMS` (com `w`,`h` do arquivo gerado e `c`,`r` do mosaico).

## Deploy

```powershell
./deploy.ps1             # sync + cache-control
./deploy.ps1 -QuickHtml  # só HTML/JS
```

## 3DVista

Trechos prontos em `3dvista-snippets.md`: `GaleriaImagens(1|0)`, `GaleriaPlantas(1|0)` e `GaleriaVideo(1|0)`.

## Pendências

- Legendas das imagens e nomes das plantas ("Padrão 1/2", "Opção 01–14") descrevem o que se vê; revisar com o cliente.
