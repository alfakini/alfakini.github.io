---
title: KSM Society
description: Interface open source da Kusama Society, um clube de membros na rede Kusama em que a prova de filiação é uma tatuagem.
category: software
tags:
  - blockchain
  - kusama
  - polkadot
  - react
  - open-source
institutions:
  - Kappa Sigma Mu
start_at: '2021-04'
end_at: '2022'
gallery:
  - './ksm-society-home.webp'
  - './ksm-society-gil-home.webp'
  - './ksm-society-canary-grid.webp'
  - './ksm-society-canary-spots.webp'
links:
  - label: Site
    href: https://ksmsociety.io
  - label: GitHub
    href: https://github.com/KappaSigmaMu
  - label: Cyborg Guide
    href: https://github.com/KappaSigmaMu/kappasigmamu.github.io/wiki/Cyborg-Guide
---

A Kappa Sigma Mu (KΣM), também chamada de Kusama Society ou "Kusama Human Blockchain Project", é um clube de membros que vive dentro da rede Kusama. Ela foi criada com o pallet Society do Substrate e funciona como um jogo econômico: um tesouro coletivo paga recompensas a quem entra e mantém a sua filiação. Para entrar, o candidato precisa apresentar a "Proof-of-Ink" (PoI), uma tatuagem permanente com o símbolo da Kusama e o identificador do membro que entrou antes dele.

Em 2021 participei, com meus amigos, da criação do [ksmsociety.io](https://ksmsociety.io), a interface dedicada da sociedade.

![Página inicial do ksmsociety.io, com o canário 3D da sociedade](./ksm-society-home.webp)

## A ideia por trás do jogo

A sociedade foi fundada em 2020 por um membro anônimo, meses depois do lançamento da Kusama, a rede canário da Polkadot. O objetivo declarado é tornar a rede e as suas funcionalidades conhecidas por pessoas não técnicas, experimentar novas formas de organização e tornar visível a ligação entre o mundo onchain e o mundo offchain.

Cada tatuagem carrega o identificador do membro anterior (o "Head") e um símbolo da Kusama, que pode ser o hash gênese da rede. O resultado é uma corrente humana em que cada membro é um bloco. As referências conceituais são o [Manifesto Ciborgue](https://en.wikipedia.org/wiki/A_Cyborg_Manifesto), de Donna Haraway, e o filme ["Kusama's Self-Obliteration"](https://www.youtube.com/watch?v=n6wnhLqJqVE), de Yayoi Kusama.

## Como alguém vira ciborgue

A jornada tem quatro níveis, e o site acompanha o usuário em cada um deles.

1. Human: a pessoa conecta a sua carteira Polkadot.
2. Bidder: faz um lance com o valor em KSM que quer receber pela tatuagem. A seleção é um leilão reverso: a cada rotação semanal entram os menores lances cuja soma cabe no pote da rodada.
3. Candidate: com o lance aceito, o candidato faz a tatuagem e envia a prova para os membros, que votam.
4. Cyborg: aprovado, o candidato reivindica a filiação, passa a votar em novos candidatos e, depois de um período de carência, pode sacar o valor do lance.

![Guia da jornada, com os níveis Human, Bidder e Candidate](./ksm-society-journey-levels.webp)

Membros também têm obrigações. A cada rotação um membro é sorteado como "Skeptic" e é obrigado a votar. Quem não vota recebe um strike, e dez strikes levam à suspensão. Outro membro é escolhido como "Defender" e precisa provar que a tatuagem continua lá.

![Malha 3D do canário renderizada pelo canary-component](./ksm-society-canary-component.webp)

## Gil Futurível

Em 2022 a sociedade fez uma parceria com Gilberto Gil para celebrar os seus 80 anos. Quem fez essa parte foi o Lauro Gripa. Eu já não estava mais envolvido no projeto, mas achei muito legal. O projeto usou captura volumétrica para gerar um modelo 3D do artista e registrar uma memória simbólica dele na blockchain da Kusama, imutável e impossível de censurar. Uma página do site mostra o busto de Gil no lugar do canário, com os membros como pontos de luz sobre ele.

![Página da parceria com Gilberto Gil, com o busto 3D do artista no lugar do canário](./ksm-society-gil-home.webp)

![Malha 3D do busto de Gilberto Gil, gerado por captura volumétrica](./ksm-society-gil-wireframe.webp)

A ligação vem de "Futurível", canção que Gil compôs na prisão, em 1969, durante a ditadura militar, e lançou no álbum "Cérebro Eletrônico". A letra antecipa a figura do ciborgue e um futuro em que "a felicidade é feita de metal", anos antes do manifesto de Haraway (1985). Como Ministro da Cultura (2003-2008), Gil defendeu o software livre e o que chamava de "sociedades digitais livres", o que lhe rendeu o apelido de "Ministro da Contracultura".

![Gilberto Gil, "Futurível" (1969)](https://www.youtube.com/embed/sAyGHbFx0V0)

- [Proposta original da parceria](https://docs.google.com/document/d/1trsjncEMSRT2u2eSh1IsQfB9o7tfh9s4moMbA2op6RA/edit)
- [Vídeo conceitual do projeto](https://drive.google.com/file/d/12UKovpx6gH7WN2q7wpeRrh4YRAqezBHG/preview)

## Referências

- [Cyborg Guide (wiki da sociedade)](https://github.com/KappaSigmaMu/kappasigmamu.github.io/wiki/Cyborg-Guide)
- [Regras da Proof-of-Ink](https://ksmsociety.io/explore/poi/rules)
- [Pallet Society do Substrate](https://github.com/paritytech/substrate/tree/master/frame/society)
- [Motion 186 na Kusama](https://kusama.polkassembly.io/motion/186)
- [Canal da sociedade no Element](https://matrix.to/#/!BUmiAAnAYSRGarqwOt:matrix.parity.io?via=matrix.parity.io&via=matrix.org&via=web3.foundation)
- [Brand book (Google Drive)](https://drive.google.com/drive/folders/1ReG63yRvPgIRRyryDTbrACHELcZoMkA3)
- [Calculadora do período de carência](https://www.desmos.com/calculator/2siqdid5jy)
- [A Cyborg Manifesto, Donna Haraway (1985)](https://web.archive.org/web/20120214194015/http://www.stanford.edu/dept/HPS/Haraway/CyborgManifesto.html)
- [Álbum "Gilberto Gil" (Cérebro Eletrônico), 1969](https://en.wikipedia.org/wiki/Gilberto_Gil_(1969_album))

Vídeo "The Third Generation", indicado na wiki da sociedade:

![The Third Generation, de Miguel Marques](https://www.youtube.com/embed/zkopOJQvmFk)
