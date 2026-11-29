---
title: Phytonetiké
description: A cyborg plant by Coletivo MuSA that walks on its own in search of light, built with an Arduino, sensors, an artificial neural network, and a motorized base.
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
  - label: Photos on Flickr
    href: https://www.flickr.com/photos/alfakini/sets/72157624277544742/
  - label: MuSA page (web archive)
    href: https://web.archive.org/web/20131102184521/http://musa.cc/2010/06/phytonetike/
---

In 2010, I was part of Coletivo MuSA (Multimídia, Sistemas e Arte), an art and technology collective formed by UDESC students in Joinville, Brazil. Phytonetiké is the cyborg plant we built that year. The name joins the Greek words _phytos_ (plant) and _kibernetiké_ (cybernetics).

![Phytonetiké on display in 2010, its base covered in moss](./phytonetike-exposicao.webp)

We mounted a potted palm on a motorized base and wired it to an Arduino with light, moisture, and temperature sensors. The sensors extend the plant's senses, an artificial neural network decides what to do, and the wheels let it act: it walks around on its own looking for light and reacts when it is watered. We wanted to discuss the boundaries between the organic and the inorganic, the natural and the artificial, and the development of cyborg organisms. The inspiration was "Breathing: organismo híbrido", a work by Guto Nóbrega.

The video below, [published on Vimeo](https://vimeo.com/13024879) by Gabriela Thumé in July 2010, shows the plant moving.

![Phytonetiké walking across the floor](/projects/2010-phytonetike/phytonetike.mp4)

## How it works

To make decisions, the plant uses an artificial neural network, trained to look for places with pleasant light and temperature [^musa].

Four light sensors, two at the front and two at the back, measure the light around the plant, a sensor in the soil measures moisture, and two switches detect collisions. In low light, the plant walks toward the brighter side; when the light is pleasant, it stays still. If it hits something, it reverses and steers away. When it is watered, it shakes back and forth and plays a happy sound.

During testing, we also connected a graphic LCD to show the plant's "mood".

![Graphic LCD showing a sad face during testing](./phytonetike-display-humor.webp)

![MuSA members assembling the prototype](./phytonetike-equipe.webp)

![Covering the base with moss](./phytonetike-musgo.webp)

## Exhibitions

In July 2010, Phytonetiké was part of the exhibition "Mimesis Mülleriana - uma Plagiocombinação" at the Galeria Municipal Victor Kursancew in Joinville. In September, the magazine ARede called it "um dos xodós do coletivo" (one of the collective's darlings) in the article ["Além da imaginação"](https://web.archive.org/web/20130606131535/http://musa.cc:80/2010/11/musa-na-revista-arede/), by Bárbara Ablas.

From February 22 to March 31, 2011, the plant was on display at SESC Belenzinho in São Paulo. The poster is by [Bruna Payão](https://cargocollective.com/payao/PHYTONETIKE), and the code on GitHub dates from that period.

![Poster for the SESC Belenzinho exhibition, with art by Bruna Payão](./phytonetike-cartaz-sesc.webp)

[^musa]: Coletivo MuSA, ["Phytonetiké"](https://web.archive.org/web/20131102184521/http://musa.cc/2010/06/phytonetike/), June 14, 2010.
