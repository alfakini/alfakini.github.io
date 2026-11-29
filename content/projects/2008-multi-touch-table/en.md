---
title: Multi-touch table
description: An interactive touch table built from scratch by the group that became Coletivo MuSA, across four prototypes over two years.
category: hardware
tags:
  - hardware
  - multi-touch
  - open-source
  - art
  - education
institutions:
  - Coletivo MuSA
  - UDESC
start_at: '2008-11'
end_at: '2010-11'
gallery:
  - './multitouch-2008-prototipo-1-caixa-papelao.webp'
  - './multitouch-2009-prototipo-2-acrilico-azul.webp'
  - './multitouch-2010-prototipo-3-laser-llp.webp'
  - './multitouch-2010-versao-1-mesa-preta.webp'
links:
  - label: Original table post (MuSA, in Portuguese)
    href: https://musa.github.io/musa/projetos/mesa-multi-toque/
  - label: MTmini workshop post (MuSA, in Portuguese)
    href: https://musa.github.io/musa/oficinas/oficina-de-contrucao-da-mtmini/
  - label: Monome MT on GitHub
    href: https://github.com/alfakini/monomemt
---

The multi-touch table was the first hardware project of the physical computing group at UDESC in Joinville, which later became [Coletivo MuSA (Multimídia, Sistemas e Arte)](https://musa.github.io). It was an interactive table built from scratch with free software, and it was exciting because multi-touch was still rare: the iPhone had only just been released. It started with a cardboard box and a sheet of glass, went through four prototypes in two years, and became the group's showcase at workshops, at FISL, and in art installations. The team was Vilson Vieira, our professor, Dino Magri, Oriel Frigo, and me.

![Prototype 1, on November 27, 2008: the cardboard box with the butter paper surface, the projector, and the laptop](./multitouch-2008-prototipo-1-caixa-papelao.webp)

## The cardboard box

On November 27, 2008, we met at Colméia to assemble a first multi-touch table prototype. For the hardware we used a cardboard box with a glass lid, wrapped in butter paper. Inside the box, a simple webcam. Colméia, UDESC's free software group, lent us the space for the first tests.

The software was [tbeta](https://hackaday.com/2008/11/28/tbeta-cross-platform-multitouch/), which uses image filters to find fingers. The bill of materials came from [MTmini](https://web.archive.org/web/20100208061617/http://sethsandler.com:80/multitouch/mtmini/), the low-cost multi-touch table documented by the [NUI Group](https://nuigroup.com) community.

In this first prototype, the table was not yet the screen. The paper surface sat on top of the box, and a projector connected to a laptop, next to it, threw the image on the wall: fingers touched the paper and the response showed up in the projection, as you can see in the video below.

![Testing prototype 1, with the projection on the wall](/projects/2008-multi-touch-table/multitouch-2008-prototipo-1-teste.mp4)

## The FTIR table

In January 2009, the group took apart an LCD monitor for a project called "LCD Multitoque" and soldered the first infrared LEDs.

We chose FTIR (Frustrated Total Internal Reflection, created by Jeff Han) because it was well documented. Infrared light stays trapped inside the acrylic; when a finger touches it, light escapes at that spot and the camera sees a bright blob. The final table used 38 LEDs, 17 on each of two edges. The image came from a projector bounced off a mirror, and tracking came from a Sony PS3Eye camera with an infrared filter.

![Prototype 2, on February 14, 2009: the lit acrylic](./multitouch-2009-prototipo-2-acrilico-azul.webp)

![Diagram of the table: infrared LEDs on the acrylic, PS3Eye camera, projector, mirror, and a PC running CCV, TUIO, and Processing](./multitouch-2009-esquema-ftir.webp)

![The MuSA FTIR multi-touch table at work, at UDESC Joinville, in 2009](./multitouch-2009-mesa-pronta-toque.webp)

## Software and the multi-touch stack

The second phase was software. CCV reads the camera video, finds the fingers, and sends the touches, through the TUIO protocol, to applications such as Processing.

The demo application was the multi-touch stack: rectangles on the screen that represent a data stack. One finger drags an element to the top and two fingers pop it. The plan was to extend the idea to lists and trees, as a teaching aid for UDESC's data structures classes.

![The multi-touch stack in Processing, the table's demo application](./multitouch-2009-pilha-multitoque.webp)

In the second half of 2009, we used the technology in an art installation, "Mar Memorial Dinâmico", made with Yara Guasque and GPTaipi, from Ceart/UDESC, at the Ratones mangrove.

![Mangrove visualization: a map with fiducial tags read by camera and TUIO](./multitouch-2009-manguezais.webp)

The same technology also went to Portugal, at museum scale, in the [interactive tunnel at the Guimarães Science Center](/en/projects/2008-multi-touch-tunnel/).

## Laser and Version 1.0

In 2010 we changed technique. Laser Light Plane (LLP) removes the need for an LED array: line lasers sweep the surface and the camera sees the glow of the fingers. In June came Prototype 3, a wooden frame with a laser glued in the corner and the camera underneath.

![Testing the table with CCV, on June 30, 2010: a hand touches the surface and the screen shows the camera images](./multitouch-2010-mesa-ccv-toque.webp)

![Version 1.0, in September 2010: the black structure](./multitouch-2010-versao-1-mesa-preta.webp)

## Monome MT

Monome MT was a small music experiment I made: an implementation of the [monome](https://monome.org), the grid of buttons that controls sounds, for multi-touch surfaces. Written in Python with the pyMT framework, it draws an 8x8 button grid on the screen, works with monome applications (we tested with axiome, in Pure Data), and lets you rotate and scale the grid with your fingers. It was the bridge between multi-touch and the Arduinome, another group project, a monome clone built on Arduino.

![Monome MT: the pyMT button grid connected to axiome](./multitouch-2010-monomemt-grade.webp)

## Workshops and visibility

In July 2010, the table was one of two attractions open to collective building at the [Ateliê Livre at FISL 11](https://musa.github.io/musa/oficinas/atelie-livre/). In an interview with the magazine [ARede](https://musa.github.io/musa/sobre/musa-na-revista-arede/), I explained: "A mesa multitoque é um computador com uma tela sensível ao toque, que dispensa o mouse ou teclado para interagir com o conteúdo" (a multi-touch table is a computer with a touch-sensitive screen that needs no mouse or keyboard to interact with content).

In October and November 2010, at UDESC's XII Computing Week, we ran the MTmini building workshop: 15 students built a low-cost multi-touch interface from scratch, and there was also a demo of CCV and pyMT applications.

![MTmini building workshop at UDESC's XII Computing Week, in November 2010](./multitouch-2010-oficina-mtmini.webp)

## What remains

Multi-touch is no longer new. What was a lab prototype in 2009 is now in every phone, and the table has had no activity since 2010. At the time, though, we reproduced in Joinville, with free software and hardware only, what was seen only in products such as the Microsoft Surface.

The table was the group's first physical object and started the conversation that led to the 2010 plan for an open lab, which only came back in 2016 as [Fab Lab Joinville](https://www.fablabjoinville.com.br/). The taste for building physical interfaces carried on there, with laser cutting, CNC milling, and 3D printers.
