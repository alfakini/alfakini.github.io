---
title: Mesa multitoque
description: Mesa interativa de toque construída do zero pelo grupo que viria a ser o Coletivo MuSA, em quatro protótipos ao longo de dois anos.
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
  - label: Post original da mesa (MuSA)
    href: https://musa.github.io/musa/projetos/mesa-multi-toque/
  - label: Post da oficina MTmini (MuSA)
    href: https://musa.github.io/musa/oficinas/oficina-de-contrucao-da-mtmini/
  - label: Monome MT no GitHub
    href: https://github.com/alfakini/monomemt
---

A mesa multitoque foi o primeiro projeto de hardware do grupo de computação física da UDESC, em Joinville, que depois virou o [Coletivo MuSA (Multimídia, Sistemas e Arte)](https://musa.github.io). Era uma mesa interativa feita do zero, com software livre, e foi empolgante porque o multitoque ainda era raro: o iPhone tinha sido lançado havia pouco tempo. Começou com uma caixa de papelão e um vidro, passou por quatro protótipos em dois anos e virou a vitrine do grupo em oficinas, no FISL e em instalações de arte. Participaram Vilson Vieira, nosso professor, Dino Magri, Oriel Frigo e eu.

![Protótipo 1, em 27 de novembro de 2008: a caixa de papelão com a superfície de papel manteiga, o projetor e o notebook](./multitouch-2008-prototipo-1-caixa-papelao.webp)

## A caixa de papelão

Em 27 de novembro de 2008, nos reunimos no Colméia para montar um primeiro protótipo de mesa multitoque. Para o hardware usamos uma caixa de papelão com uma tampa de vidro, envolto em papel manteiga. Dentro da caixa uma webcam simples. O Colméia, grupo de software livre da UDESC, cedeu o espaço dos primeiros testes.

O software que usamos foi o [tbeta](https://hackaday.com/2008/11/28/tbeta-cross-platform-multitouch/), que usa filtros de imagem para achar os dedos. A lista de materiais era a da [MTmini](https://web.archive.org/web/20100208061617/http://sethsandler.com:80/multitouch/mtmini/), a mesa multitoque de baixo custo documentada pela comunidade [NUI Group](https://nuigroup.com).

Nesse primeiro protótipo, a mesa ainda não era a tela. A superfície de papel ficava sobre a caixa, e um projetor ligado a um notebook, ao lado, jogava a imagem na parede: os dedos tocavam o papel e a resposta aparecia na projeção, como dá para ver no vídeo a seguir.

![Teste do protótipo 1, com a projeção na parede](/projects/2008-multi-touch-table/multitouch-2008-prototipo-1-teste.mp4)

## A mesa FTIR

Em janeiro de 2009, o grupo desmontou um monitor LCD para o projeto "LCD Multitoque" e soldou os primeiros LEDs infravermelhos.

Escolhemos a técnica FTIR (Frustrated Total Internal Reflection, criada por Jeff Han) porque estava bem documentada. A luz infravermelha fica presa dentro do acrílico; quando um dedo encosta, ela escapa naquele ponto e a câmera enxerga um clarão. A mesa final usou 38 LEDs, em duas arestas de 17. A imagem vinha de um projetor refletido em um espelho, e a captura, de uma câmera Sony PS3Eye com filtro infravermelho.

![Protótipo 2, em 14 de fevereiro de 2009: o acrílico iluminado](./multitouch-2009-prototipo-2-acrilico-azul.webp)

![Esquema da mesa: LEDs infravermelhos no acrílico, câmera PS3Eye, projetor, espelho e um PC com CCV, TUIO e Processing](./multitouch-2009-esquema-ftir.webp)

![A mesa multitoque FTIR do MuSA funcionando, na UDESC Joinville, em 2009](./multitouch-2009-mesa-pronta-toque.webp)

## Software e a stack multitoque

A segunda fase foi o software. O CCV lê o vídeo da câmera, acha os dedos e envia os toques, pelo protocolo TUIO, para aplicativos como o Processing.

A aplicação de demonstração foi a pilha multitoque: retângulos na tela que representam uma pilha de dados. Um dedo arrasta um elemento para o topo e dois dedos desempilham. O plano era estender a ideia para listas e árvores, como apoio às aulas de estruturas de dados da UDESC.

![A pilha multitoque em Processing, o aplicativo de demonstração da mesa](./multitouch-2009-pilha-multitoque.webp)

No segundo semestre de 2009, usamos a tecnologia em uma instalação artística, o "Mar Memorial Dinâmico", feita com Yara Guasque e o GPTaipi, do Ceart/UDESC, no manguezal do Ratones.

![Visualização de manguezais: um mapa com tags fiduciais lidas por câmera e TUIO](./multitouch-2009-manguezais.webp)

A mesma tecnologia também seguiu para Portugal, em escala de museu, no [túnel interativo do Centro de Ciência Viva de Guimarães](/projects/2008-multi-touch-tunnel/).

## Laser e a Versão 1.0

Em 2010 trocamos a técnica. O Laser Light Plane (LLP) dispensa a matriz de LEDs: lasers de linha varrem a superfície e a câmera vê o brilho dos dedos. Em junho saiu o Protótipo 3, uma moldura de madeira com um laser colado no canto e a câmera embaixo.

![Teste da mesa com o CCV, em 30 de junho de 2010: a mão toca a superfície e a tela mostra as imagens da câmera](./multitouch-2010-mesa-ccv-toque.webp)

![Versão 1.0, em setembro de 2010: estrutura preta](./multitouch-2010-versao-1-mesa-preta.webp)

## Monome MT

O Monome MT foi um experimento que fiz de música: uma implementação do [monome](https://monome.org), a grade de botões que controla sons, para superfícies multitoque. Escrito em Python com o framework pyMT, desenha uma grade de 8x8 botões na tela, funciona com aplicativos do monome (testamos com o axiome, em Pure Data) e permite girar e escalar a grade com os dedos. Era a ponte entre o multitoque e o Arduinome, outro projeto do grupo, um clone do monome com Arduino.

![Monome MT: a grade de botões em pyMT ligada ao axiome](./multitouch-2010-monomemt-grade.webp)

## Oficinas e visibilidade

Em julho de 2010, a mesa foi uma das duas atrações abertas à construção coletiva no [Ateliê Livre do FISL 11](https://musa.github.io/musa/oficinas/atelie-livre/). Em entrevista para a [revista ARede](https://musa.github.io/musa/sobre/musa-na-revista-arede/), expliquei: "A mesa multitoque é um computador com uma tela sensível ao toque, que dispensa o mouse ou teclado para interagir com o conteúdo".

Entre outubro e novembro de 2010, na XII Semana da Computação da UDESC, fizemos a oficina de construção da MTmini: 15 acadêmicos montaram uma interface multitoque de baixo custo do zero, e ainda houve demonstração do CCV e de aplicações em pyMT.

![Oficina de construção da MTmini na XII Semana da Computação da UDESC, em novembro de 2010](./multitouch-2010-oficina-mtmini.webp)

## O que ficou

O multitoque deixou de ser novidade. O que era um protótipo de laboratório em 2009 está hoje em todo celular, e a mesa não tem atividade desde 2010. Na época, porém, reproduzimos em Joinville, só com software e hardware livres, o que se via apenas em produtos como o Microsoft Surface.

A mesa foi o primeiro objeto físico do grupo e abriu a conversa que levou ao projeto de um laboratório aberto em 2010, que só voltou a existir em 2016 como o [Fab Lab Joinville](https://www.fablabjoinville.com.br/). O gosto por construir interfaces físicas continuou lá, com corte a laser, fresa CNC e impressoras 3D.
