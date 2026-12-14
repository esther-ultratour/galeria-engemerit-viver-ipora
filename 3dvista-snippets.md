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

## Transição com o ícone (iniciar experiência e home)

Carregada junto com o loader. Nos botões **Iniciar experiência** e **Home**, mantenha a ação nativa
de troca de panorama e acrescente uma ação JavaScript:

```js
animateTransitionLogo(1);
setTimeout(() => { animateTransitionLogo(0); }, 1200);
```

## 3. Fade global na troca de período (diurno ↔ entardecer)

No botão de troca, monte a sequência de ações nesta ordem:

1. **JavaScript:** `FadePeriodo(1);`        (tela escurece)
2. **Wait / Delay:** 500 ms                  (espera o fade terminar)
3. *Ação original de troca de período*
4. **Wait / Delay:** 300 ms                  (deixa o novo período carregar)
5. **JavaScript:** `FadePeriodo(0);`        (tela revela)

Opcional: `FadePeriodo(1, 700, '#107F81')` muda duração e cor da cortina.
