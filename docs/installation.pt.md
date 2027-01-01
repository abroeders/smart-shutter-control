<!-- source: a0b4bfb5f3ce -->
# Instalação {#installation}

## Requisitos {#requirements}

- Home Assistant 2026.3 ou mais recente.
- Estores como entidades `cover` que possam ser **colocadas numa posição** (por exemplo módulos de estores
  Z-Wave, Zigbee ou Shelly). A integração não comunica ela própria com o hardware; move estas covers.
- Um sensor de temperatura exterior.
- Recomendado: um ou mais sensores de potência FV ou sensores de luz exterior (lux), usados para saber se o sol
  brilha mesmo (um dos dois tipos, não ambos; ver [Configuração](configuration.md)), um sensor de vento ou de
  rajadas (tempestade) e um sensor de potência em cada módulo de estore (calibração e deteção de operação
  manual). Opcionalmente, um sensor de luz numa janela, que decide apenas para esse estore se está sol.

## Instalar a partir do Marketplace (Home Assistant 2026.11 e posterior) {#install-from-the-marketplace-home-assistant-202611-and-later}

O Smart Shutter Control está no catálogo próprio do Marketplace.

1. *Definições → Marketplace*, procure **Smart Shutter Control**.
2. Abra-o e selecione **Instalar**, verifique a versão, **Instalar**.
3. Reinicie o Home Assistant.

O Marketplace precisa de uma conta GitHub associada (pede-a da primeira vez).

## Instalar com o HACS (Home Assistant 2026.3 a 2026.10) {#install-with-hacs-home-assistant-20263-to-202610}

1. HACS → procure **Smart Shutter Control** (categoria *Integração*), *Transferir*.
2. Reinicie o Home Assistant.

Instalação manual: copie `custom_components/smart_shutter_control` para o seu `config/custom_components/` e
reinicie.

## Adicionar o controlador base {#add-the-base-controller}

*Definições → Dispositivos e serviços → Adicionar integração → Smart Shutter Control.*

![Smart Shutter Control na pesquisa de Adicionar integração](images/ha-install-search.png)

1. **Nome**, por exemplo *Casa*.

    ![Dar um nome ao controlador base](images/ha-install-name.png)

2. **Fontes** (ver [Configuração](configuration.md#sources)): temperatura exterior (obrigatória), meteorologia,
   sensores de velocidade do vento e de rajadas, e a fonte de sol: *Potência FV* (sensores de potência FV,
   potência de pico FV), *Sensores de luz (lux)* (sensores de luz, o limite «Sol a partir de») ou *Nenhuma*.
   Uma segunda página mostra apenas os campos da fonte de sol escolhida.

    ![Formulário de fontes do controlador base](images/ha-install-sources.png)

O controlador base é um dispositivo próprio. Contém as definições partilhadas por todos os estores.

## Adicionar os estores {#add-the-shutters}

Na página da integração: **Adicionar estore ou persiana** (uma vez por estore).

![Formulário de adicionar estore ou persiana](images/ha-install-shutter.png)

1. **Estore**: a entidade cover existente; tem de suportar a definição de uma posição. Cada cover pode ter um controlador.
2. **Orientação da janela** em graus: 0 = norte, 90 = este, 180 = sul, 270 = oeste. Uma aplicação de bússola
   encostada ao vidro, virada para fora, dá o valor com uma margem de poucos graus. Uma janela virada a sudoeste
   tem 225°, uma um pouco a oeste do sul 200° (mais exemplos em [Configuração](configuration.md#window-direction-tilt-and-sun-elevations)).
3. Os outros campos têm valores por omissão razoáveis; ver [Configuração](configuration.md#a-shutter).

Cada estore passa a ser um dispositivo sob o controlador base, com as suas próprias entidades, entre elas uma
nova entidade cover. Use essa nos painéis e nas automatizações: mostra e aceita posições reais (calibradas), e
os seus comandos contam de imediato como manuais. Os movimentos feitos por um interruptor de parede ou pela
aplicação do próprio módulo também são reconhecidos.

## Depois {#then}

- [Calibre](calibration.md) cada estore, para que as posições sejam posições reais.
- Verifique o [horário base](configuration.md#schedule) (horas da manhã e da noite).
- Adicione o [cartão](card.md) a um painel.
- Desligue as automatizações que já movam estes estores, ou lutarão umas contra as outras. Vai mudar um estore
  de cada vez? Desligue *Controlo automático* nos estores que as suas automatizações ainda movem.
- Conte com um **período de aprendizagem**: nas primeiras semanas a integração aprende quanto sol os seus
  painéis FV ou sensores de luz veem com céu limpo (ver [Aprendizagem](how-it-works.md#learning-the-first-weeks)).
  Até lá, estima a partir da *Potência de pico FV* e do tempo, por isso indique corretamente a potência de pico
  dos painéis.

## Atualizar e remover {#update-and-remove}

- Atualizar: o Marketplace (ou o HACS) mostra a nova versão em *Definições → Atualizações*; instale-a e
  reinicie. Depois de uma atualização, recarregue o navegador para que seja usado o novo cartão.
- Remover: *Definições → Dispositivos e serviços → Smart Shutter Control → ⋮ → Eliminar*. Os seus estores ficam como estão.
