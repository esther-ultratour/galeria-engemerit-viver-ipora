# Trechos para colar no 3DVista — Viver Iporá (Engemerit)

## 1. Loader — cole no **JavaScript global do projeto** (roda uma vez)

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/Engemerit/ferramentas/galeria/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

## 2. Botões — cole na **action** do hotspot/botão

```js
GaleriaImagens(1);   // abre a galeria de imagens   · GaleriaImagens(0) fecha
GaleriaPlantas(1);   // abre implantação + plantas  · GaleriaPlantas(0) fecha
GaleriaVideo(1);     // abre o vídeo                · GaleriaVideo(0) fecha
```

## Transição com o ícone (troca de cena)

Carregada junto com o loader. Ordem das ações no botão:

1. **JavaScript:** `animateTransitionLogo(1);`   (cobre a tela com o ícone)
2. **Wait:** 900 ms
3. *Ação original de troca de cena*
4. **Wait:** 300 ms
5. **JavaScript:** `animateTransitionLogo(0);`   (revela a cena nova)

## 3. Fade global na troca de período (diurno ↔ entardecer)

No botão de troca, monte a sequência de ações nesta ordem:

1. **JavaScript:** `FadePeriodo(1);`        (tela escurece)
2. **Wait / Delay:** 500 ms                  (espera o fade terminar)
3. *Ação original de troca de período*
4. **Wait / Delay:** 300 ms                  (deixa o novo período carregar)
5. **JavaScript:** `FadePeriodo(0);`        (tela revela)

Opcional: `FadePeriodo(1, 700, '#107F81')` muda duração e cor da cortina.
