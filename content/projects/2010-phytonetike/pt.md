---
title: Phytonetiké
description: Planta ciborgue do Coletivo MuSA que anda sozinha em busca de luz, construída com um Arduino, sensores, uma rede neural artificial e uma base motorizada.
category: hardware
tags:
  - hardware
  - arduino
  - robotics
  - art
institutions:
  - Coletivo MuSA
start_at: '2010-06'
end_at: '2011-03'
gallery:
  - './phytonetike-cartaz-detalhe.webp'
  - './phytonetike-planta-ciborgue.webp'
  - './phytonetike-display-humor.webp'
  - './phytonetike-base-rodas.webp'
links:
  - label: GitHub
    href: https://github.com/dinomagri/Phytonetike
  - label: Fotos no Flickr
    href: https://www.flickr.com/photos/alfakini/sets/72157624277544742/
  - label: Página do MuSA (web archive)
    href: https://web.archive.org/web/20131102184521/http://musa.cc/2010/06/phytonetike/
---

Em 2010, fiz parte do Coletivo MuSA (Multimídia, Sistemas e Arte), um coletivo de arte e tecnologia formado por estudantes da UDESC em Joinville. A Phytonetiké é a planta ciborgue que construímos naquele ano. O nome junta as palavras gregas _phytos_ (planta) e _kibernetiké_ (cibernética).

![A Phytonetiké em exposição em 2010, com a base coberta de musgo](./phytonetike-exposicao.webp)

Montamos uma palmeira de vaso sobre uma base motorizada e a ligamos a um Arduino com sensores de luminosidade, umidade e temperatura. Os sensores estendem os sentidos da planta, uma rede neural artificial decide o que fazer e as rodas dão a ela a capacidade de agir: ela anda sozinha pelo ambiente em busca de luz e reage quando é regada. Queríamos discutir os limites entre o orgânico e o inorgânico, o natural e o artificial, e o desenvolvimento de organismos ciborgues. A inspiração foi "Breathing: organismo híbrido", obra de Guto Nóbrega.

O vídeo abaixo, [publicado no Vimeo](https://vimeo.com/13024879) por Gabriela Thumé em julho de 2010, mostra a planta em movimento.

![A Phytonetiké andando pelo chão](/projects/2010-phytonetike/phytonetike.mp4)

## Como funciona

Para tomar decisões, a planta usa uma rede de neurônios artificiais, treinada para buscar lugares com luz e temperatura agradáveis [^musa].

Quatro sensores de luz, dois na frente e dois atrás, medem a luminosidade ao redor, um sensor na terra mede a umidade e duas chaves detectam colisões. Com pouca luz, a planta anda em direção ao lado mais iluminado; quando a luz está agradável, fica parada. Se bate em algo, inverte a direção e desvia. Quando é regada, ela se agita para frente e para trás e toca um som de alegria.

Durante os testes, também ligamos um LCD gráfico para mostrar o "humor" da planta.

![LCD gráfico exibindo uma carinha triste durante os testes](./phytonetike-display-humor.webp)

![Integrantes do MuSA durante a montagem do protótipo](./phytonetike-equipe.webp)

![Cobertura da base com musgo](./phytonetike-musgo.webp)

## Exposições

Em julho de 2010, a Phytonetiké participou da mostra "Mimesis Mülleriana - uma Plagiocombinação", na Galeria Municipal Victor Kursancew, em Joinville. Em setembro, a revista ARede a chamou de "um dos xodós do coletivo" na matéria ["Além da imaginação"](https://web.archive.org/web/20130606131535/http://musa.cc:80/2010/11/musa-na-revista-arede/), de Bárbara Ablas.

De 22 de fevereiro a 31 de março de 2011, a planta ficou exposta no SESC Belenzinho, em São Paulo. O cartaz é de [Bruna Payão](https://cargocollective.com/payao/PHYTONETIKE) e o código no GitHub é desse período.

![Cartaz da exposição no SESC Belenzinho, com arte de Bruna Payão](./phytonetike-cartaz-sesc.webp)

[^musa]: Coletivo MuSA, ["Phytonetiké"](https://web.archive.org/web/20131102184521/http://musa.cc/2010/06/phytonetike/), 14 de junho de 2010.
