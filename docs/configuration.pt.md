<!-- source: c257ec2625ee -->
# Configuração {#configuration}

O **controlador base** contém as definições de todos os estores. Cada **estore** tem as suas próprias
definições e pode substituir qualquer definição do horário base.

| Onde | Como abrir |
|---|---|
| Fontes | *Smart Shutter Control → ⋮ → Reconfigurar* |
| Definições base | *Smart Shutter Control → Configurar* (menu) |
| Um estore | a linha do estore na página da integração → *Reconfigurar* (menu) |

## Fontes {#sources}

| Definição | Por omissão | Efeito |
|---|---|---|
| Temperatura exterior | obrigatória | geada, proteção contra o calor, limites de temperatura, modo de inverno |
| Meteorologia | – | alternativa para «está sol?» sem uma fonte de sol, ou sem os seus valores |
| Fonte de sol | Potência FV | *Potência FV*, *Sensores de luz (lux)* ou *Nenhuma*: o que indica se o sol brilha (ver [Como funciona](how-it-works.md#is-it-sunny)). Nunca ambas; uma segunda página mostra apenas os campos da fonte escolhida |
| Sensor de velocidade do vento | – | deteção de tempestade |
| Sensor de rajadas de vento | – | deteção de tempestade |

Os sensores podem comunicar em qualquer unidade que o Home Assistant conheça: as temperaturas (exterior, da
divisão, a previsão do tempo) são convertidas para °C e as velocidades do vento para km/h ao serem lidas, por
isso um sensor em °F ou mph funciona. Um valor sem unidade conta como °C ou km/h. As definições são mostradas e
introduzidas no seu sistema de unidades: em °C e km/h com unidades métricas, em °F e mph com as unidades
habituais dos EUA (são guardadas em °C e km/h, por isso mudar de sistema de unidades mantém-nas). As definições
de comprimento também são mostradas no seu sistema de unidades: em cm e m com unidades métricas, em polegadas e
pés com as unidades habituais dos EUA (são guardadas em cm e m). Os valores por omissão abaixo são indicados
em °C e km/h.

Mudar a fonte de sol com *Reconfigurar* elimina os campos da outra fonte: um controlador base nunca mantém
sensores FV e sensores de luz em conjunto. Escolha a fonte e preencha depois a sua página.

Fonte de sol *Potência FV*:

!!! tip "Potência de pico FV: conte os painéis, não o inversor"
    20 painéis de 400 Wp são **8 kWp**, também quando o inversor tem 6 kW. Com dois sistemas cujos sensores são
    somados (um telhado da casa e um telhado da garagem), indique os painéis de ambos. Um valor demasiado baixo
    torna a potência esperada demasiado baixa, pelo que o fator solar atinge 100 % num dia enevoado e a proteção
    contra o calor ou o ofuscamento começa com demasiada facilidade enquanto a integração ainda está a aprender.

| Definição | Por omissão | Efeito |
|---|---|---|
| Sensores de potência FV | obrigatória | um ou mais, somados |
| Potência de pico FV (kWp) | – | a potência de pico total **dos painéis** por trás dos sensores de potência FV: a soma das suas potências em Wp, não a potência do inversor. Usada para uma curva aproximada de céu limpo enquanto a referência aprendida é recente (ver [Aprendizagem](how-it-works.md#learning-the-first-weeks)) |
| Inclinação dos painéis | 35° | graus a partir da horizontal (0 = plano, 90 = vertical), para essa curva |
| Orientação dos painéis | 180° | para onde os painéis estão virados (0 = norte, 90 = este, 180 = sul, 270 = oeste), para essa curva |

Fonte de sol *Sensores de luz (lux)*:

| Definição | Por omissão | Efeito |
|---|---|---|
| Sensores de luz | obrigatória | um ou mais sensores de iluminância; conta o valor mais alto. A página mostra o valor mais alto de cada sensor nos últimos 30 dias, e avisa uma vez quando um fica abaixo de 10 000 lx (provavelmente satura) |
| Sol a partir de (até aprender) | 30 000 lx | sol a partir deste valor enquanto a referência aprendida é recente (histerese de 20 %) |

## Definições base (*Configurar*) {#base-settings-configure}

### Horário {#schedule}

O horário base: todos os estores o seguem, a menos que substituam uma definição (ver
[Substituições do horário](#schedule-overrides)).

![Opções de Horário do controlador base](images/ha-config-schedule.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Fresta nos dias úteis | 08:00 | início da fase de fresta nos dias úteis |
| Abrir nos dias úteis | 08:30 | início da fase de dia nos dias úteis |
| Fresta aos fins de semana e feriados | 10:00 | o mesmo nos dias de fim de semana e feriados |
| Abrir aos fins de semana e feriados | 10:30 | o mesmo nos dias de fim de semana e feriados |
| Fase de fresta | ligada | desligada: sem fase de fresta, direto da noite para o dia |
| Não antes do nascer do sol | desligada | ligada: a fresta e a abertura esperam pelo nascer do sol (+ minutos após o nascer do sol) quando este for mais tarde |
| Minutos após o nascer do sol | 0 | só com *Não antes do nascer do sol*; −120 a 120 |
| Fase do crepúsculo | ligada | desligada: sem fase de crepúsculo, direto do dia para a noite |
| Crepúsculo: minutos após o pôr do sol | 0 | início da fase do crepúsculo; −120 a 120. Um crepúsculo que começasse à hora de fecho ou depois dela é omitido |
| Posição do crepúsculo | 35 % | posição durante o crepúsculo |
| Fechar: minutos após o pôr do sol | 15 | início da noite; −120 a 180 |
| Fechar não antes de | – | a noite nunca começa mais cedo do que isto |
| Fechar não depois de | – | a noite nunca começa mais tarde do que isto. Também usada no lugar do pôr do sol onde o sol não se põe (dia ou noite polar); sem ela, 21:00 |
| Posição aberta | 100 % | posição durante o dia (nunca acima da posição máxima do estore) |
| Posição noturna | 0 % | posição durante a fase da noite; 0 = fechado. Quando é superior a 0 % (ou a *Posição mínima* o é), o estore primeiro fecha totalmente e depois vai para lá (ver [exemplos](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Fresta noturna | desligada | ligada: a noite vai para a fresta em vez da *Posição noturna* |
| Fresta (posição do módulo, não calibrada) | 20 % | a fresta dos estores que não estão calibrados; um estore calibrado usa o seu ponto de elevação medido (ver [Calibração](calibration.md#the-assistant)) |
| Dormir até mais tarde até | 12:00 | o dormir até mais tarde termina o mais tardar a esta hora. Um dormir até mais tarde ligado depois desta hora hoje vale para a manhã de amanhã |
| Após uma ação manual | pausa até à próxima fase | *Pausa até à próxima fase*, *Pausa durante algum tempo* ou *Ignorar* (ver [operação manual](how-it-works.md#manual-operation)) |
| Pausa após uma ação manual | 120 min | só para *Pausa durante algum tempo* |
| Posição de tempestade | mais próximo | *Extremo mais próximo*, sempre *Totalmente aberta* ou sempre *Totalmente fechada* durante uma tempestade |
| Modo de inverno | ligado | desligado: o modo de inverno não se aplica |
| Inverno: fechado todo o dia a ou abaixo de | −5 °C | no inverno o estore fica fechado todo o dia a esta temperatura exterior ou abaixo dela; vazio: desligado |

**Exemplos** (por omissão: fresta 08:00, abrir 08:30, crepúsculo 0 min e fechar 15 min após o pôr do sol):

| Situação | Resultado |
|---|---|
| Dia útil de verão, pôr do sol às 21:40 | noite até às 08:00, fresta às 08:00, dia às 08:30, crepúsculo às 21:40 (35 %), noite às 21:55 |
| *Fechar não depois de* 21:30, a mesma tarde | a hora de fecho 21:55 passa a 21:30, que é anterior à hora do crepúsculo 21:40: sem fase de crepúsculo, o dia passa direto para a noite às 21:30 |
| Dia útil de inverno, pôr do sol às 16:30, *Fechar não antes de* 18:00 | dia até ao crepúsculo às 16:30 (35 %), noite às 18:00 em vez de às 16:45 |
| *Não antes do nascer do sol* ligado, nascer do sol às 08:10, 0 minutos | fresta às 08:10 (não às 08:00), dia às 08:30 |
| O mesmo, nascer do sol às 08:40 | a fresta começaria às 08:40, em simultâneo com o dia: a fresta é saltada, a noite passa direto para o dia às 08:40 |
| Domingo | as horas de fim de semana: fresta às 10:00, dia às 10:30 |

### Limiar de luz do dia {#daylight-gate}

Abrir de manhã e fechar à noite conforme a luz que há no exterior, e não apenas conforme o relógio. O limiar
só **atrasa** uma mudança do [horário](#schedule); nunca a antecipa. Precisa de um sensor de luz exterior
(lux). Tem duas páginas:

![Página do sensor de luz](images/ha-config-daylight-sensor.png)

![Página dos níveis de luz do dia](images/ha-config-daylight.png)

1. **Sensor de luz**: um sensor de iluminância exterior. Vazio: são usados os sensores de luz da fonte de sol
   (conta o valor mais alto). Sem nenhum sensor de luz, a segunda página não é oferecida e o horário
   funciona como antes.
2. **Luz do dia** (só com um sensor de luz):

| Definição | Por omissão | Efeito |
|---|---|---|
| Usar luz do dia | desligada | desligada: o horário usa apenas o relógio e o sol |
| Abrir a partir de | 400 lx | manhã: o estore abre quando a luz é pelo menos esta, **não antes** da hora de abertura do horário |
| Posição de crepúsculo em ou abaixo de | – | a posição de crepúsculo começa quando a luz desce a este nível em vez de ao pôr do sol; vazio: o pôr do sol, como antes |
| Fechar em ou abaixo de | 200 lx | noite: o estore fecha quando a luz desce a este nível, **não antes** de *Fechar não antes de* |
| O nível tem de durar | 10 min | o nível tem de se manter durante este tempo, para que uma nuvem passageira não mova o estore |
| Abrir não depois de | – | o estore abre a esta hora mesmo que ainda esteja escuro; vazio: três horas depois da hora de abertura |

*Fechar não depois de* é a hora de fecho mais tardia; vazio: duas horas depois da hora de fecho prevista. Se o
nível não for atingido até lá, o estore move-se mesmo assim.

Cada mudança é libertada **uma vez por dia**: depois de o estore abrir, uma nuvem escura ao meio-dia não o fecha
outra vez, e um reinício não repete a espera. A proteção contra o calor e o ofuscamento continuam a funcionar
por cima do horário.

**Exemplo** (*Abrir a partir de* 400 lx, manter 10 min, hora de abertura 07:00, *Abrir não depois de* 09:30):

| Situação | Resultado |
|---|---|
| 07:00, 150 lx | o estore fica fechado |
| 07:38 o nível atingiu 400 lx | 07:48: o nível manteve-se 10 minutos, o estore abre |
| Um dia de inverno muito escuro, nunca acima de 400 lx | o estore abre às 09:30 |
| Noite, *Fechar em ou abaixo de* 200 lx, *Fechar não antes de* 17:30, escuro às 16:50 | o estore fecha às 17:30 |

O sensor *Próxima ação* mostra o limiar no atributo `light_gate` (`off`, `waiting`, `passed` ou
`fallback`), o nível de luz em `light_level` e as horas de libertação em `light_released`.

### Feriados {#holidays}

Aos fins de semana e feriados, os horários usam as suas horas de fim de semana. A página tem dois passos.

![Opções de Feriados do controlador base, passo 1](images/ha-config-holidays.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Calendário de feriados | – | uma entidade de calendário, por exemplo da integração *Holiday* do Home Assistant |
| Dias de fim de semana | Sábado, Domingo | dias que usam sempre as horas de fim de semana |
| Feriados do calendário a ignorar | – | caixas de seleção com os feriados do calendário; os marcados contam como dias normais todos os anos |
| Feriados adicionais | – | um por linha: `2026-12-24` (uma vez) ou `12-31` (todos os anos), opcionalmente seguido de um nome |
| Não é feriado | – | datas do calendário que contam como dias normais, no mesmo formato |

O calendário é lido quando o Home Assistant arranca, quando o calendário fica disponível e todas as noites.

Exemplo: *Feriados adicionais* com as duas linhas abaixo tornam 24 de dezembro de 2026 um dia livre pontual, e
31 de dezembro (todos os anos) também. *Não é feriado* com `05-05` faz de 5 de maio um dia útil normal, também
quando o calendário o indica.

```
2026-12-24 Christmas Eve
12-31 New Year's Eve
```

Uma linha que não possa ser lida faz parar a página com um erro que indica os números das linhas.

### Sol {#sun}

![Opções de Sol do controlador base](images/ha-config-sun.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Sol a partir de | 60 % | potência FV ou luz (lux) como proporção do seu valor com céu limpo acima da qual conta como sol (histerese de −15 %). Com sensores de luz, aplica-se o limite fixo *Sol a partir de (até aprender)* em lux até o valor com céu limpo ser aprendido |
| Maior ângulo de incidência | 85° | o sol com um ângulo maior em relação à janela não conta como incidindo sobre ela |
| Proteção contra o calor a partir de (exterior) | 22 °C | a proteção contra o calor só atua a esta temperatura exterior ou acima, ou … |
| Proteção contra o calor a partir de (divisão) | 24 °C | … a esta temperatura da divisão ou acima (estores com sensor da divisão) |
| Dia quente a partir de (previsão) | 28 °C | máximo previsto a partir do qual a proteção contra o calor deixa de esperar pela temperatura exterior ou da divisão; vazio: desligado |
| Fechar após | 5 min | tempo de sol na janela antes de o estore descer |
| Abrir após | 20 min | tempo sem sol antes de voltar a subir |

### Tempestade e geada {#storm-and-frost}

![Opções de Tempestade e geada do controlador base](images/ha-config-storm.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Tempestade: velocidade do vento a partir de | 50 km/h | tempestade a esta velocidade do vento ou acima; vazio: não utilizado. A página mostra o valor mais alto dos últimos 30 dias |
| Tempestade: rajadas a partir de | 60 km/h | o mesmo para as rajadas |
| A tempestade termina após | 15 min | após o último valor acima de um limite |
| No escuro: a tempestade termina após | – | tempo de calma enquanto o sol está abaixo do horizonte; vazio: como acima |
| No escuro: calma abaixo de (vento) | – | no escuro a tempestade não termina enquanto o vento atingir este valor; vazio: o limite de tempestade |
| No escuro: calma abaixo de (rajadas) | – | o mesmo para as rajadas |
| Geada a ou abaixo de | 0 °C | durante a geada os estores não se movem automaticamente |
| A geada termina após | 60 min | após a temperatura ter subido acima do limite |
| Fechar acima de | – | temperatura exterior acima da qual os estores fecham, até ela voltar a estar 1 °C mais baixa; vazio: desligado |
| Fechar abaixo de | – | temperatura exterior abaixo da qual os estores fecham, até ela voltar a estar 1 °C mais alta; vazio: desligado |

*Fechar acima de* e *Fechar abaixo de* vêm antes de uma pausa manual: um estore que abra à mão volta a ser
fechado enquanto o limite se aplicar (ver [que regra ganha](how-it-works.md#which-rule-wins-examples)).

### Inverno {#winter}

![Opções de Inverno do controlador base](images/ha-config-winter.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Inverno abaixo de (média de 24 horas) | 12 °C | o modo de inverno está ativo enquanto a temperatura exterior média ponderada no tempo das últimas 24 horas estiver abaixo deste valor (histerese de 1 °C), com o seletor *Modo de inverno* em *Auto* |

### Ausente e férias {#away-and-holiday}

Quando não está ninguém em casa, o calor pode ser mantido fora mais cedo e o ofuscamento não importa; em
férias, as horas do horário também se deslocam um pouco todos os dias para que a casa pareça habitada. Ver
[Ausente e férias](how-it-works.md#away-and-holiday).

![Opções de Ausente e férias do controlador base](images/ha-config-away.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Entidade de presença | nenhuma | uma `zone.home` (conta as pessoas na zona), uma `person` ou `device_tracker`, um `group` ou um `binary_sensor` (ligado: há alguém em casa). Vazio: a casa nunca está ausente, a menos que o interruptor *Férias* esteja ligado |
| Ausente após | 15 min | quanto tempo não deve estar ninguém em casa antes de a casa contar como ausente; chegar a casa conta de imediato |
| Ausente: proteção contra o calor mais baixa em | 3 °C | ambos os limites de calor (exterior e divisão) ficam tanto mais baixos enquanto está ausente |
| Férias: deslocamento horário até | 30 min | o maior deslocamento aleatório das horas do horário em férias; 0: sem deslocamento |

### Idioma {#language}

![Opções de Idioma do controlador base](images/ha-config-language.png)

Os ecrãs de definições, os nomes das entidades, os valores de estado e as reparações vêm nos mesmos onze
idiomas; o Home Assistant mostra-os no idioma do seu perfil. Uma variante regional usa o conjunto mais próximo:
o português do Brasil (`pt-BR`) mostra português, o chinês tradicional (`zh-Hant`) mostra chinês simplificado,
o alemão suíço mostra alemão. Qualquer outro idioma mostra inglês.

| Definição | Por omissão | Efeito |
|---|---|---|
| Idioma | Idioma do sistema | o idioma do cartão e dos nomes das entidades: o do sistema ou um de onze idiomas (English, Nederlands, Deutsch, Français, Español, Português, Italiano, 简体中文 (chinês simplificado), 한국어 (coreano), 日本語 (japonês) e ไทย (tailandês)). Os ecrãs de definições e os valores de estado nos cartões do próprio Home Assistant seguem sempre o idioma do seu perfil |

## Um estore {#a-shutter}

*Reconfigurar* abre um menu: **Definições**, **Substituições do horário**, **Repor o horário base**,
**Calibrar** (o assistente, ou uma tabela dos pontos medidos; ver [Calibração](calibration.md)),
**Luz do dia (substituições)**, **Adicionar um ponto de calibração**, **Horizonte** e **Contactos de janela e porta**.

### Definições {#settings}

Adicionar um estore e as *Definições* têm duas páginas. A primeira pergunta qual é a cover e o seu **tipo**; a
segunda mostra as definições adequadas a esse tipo.

![As Definições de um estore](images/ha-config-shutter.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Tipo | Estore de enrolar | *Estore de enrolar* ou *Estore veneziano (experimental)* (ver [Persianas venezianas](#venetian-blinds)) |
| Estore | obrigatória | a entidade cover que move o estore; tem de suportar uma posição |
| Nome | o nome da cover | o nome do dispositivo do estore |
| Orientação da janela | obrigatória | graus, 0 = norte, 90 = este, 180 = sul, 270 = oeste: a direção para onde o vidro está virado (ver [exemplos](#window-direction-tilt-and-sun-elevations)) |
| Inclinação da janela | 90° | graus a partir da horizontal: 90 = vertical, 0 = plana; menos para uma janela de telhado |
| Elevação mínima do sol | 0° | abaixo disto o sol fica bloqueado (edifícios, árvores); um [horizonte](#horizon) pode aumentá-la por direção. Tem de estar abaixo da máxima |
| Elevação máxima do sol | 90° | acima disto o sol fica bloqueado (um beiral, uma varanda) |
| Sensor de temperatura da divisão | – | para *Proteção contra o calor a partir de (divisão)* |
| Sensor de potência do motor | encontrado no dispositivo da cover | indica quando o motor trabalha: usado pela calibração e para reconhecer de imediato movimentos manuais |
| Tempo de curso | – | segundos de totalmente aberto a totalmente fechado; medido pela calibração quando não há sensor de potência do motor |
| Posição máxima | 100 % | o controlo automático nunca abre mais o estore; à mão é possível. Abaixo de 100 %, o estore fecha numa tempestade (ver [exemplos](#maximum-position)) |
| Posição mínima | 0 % | o controlo automático nunca fecha mais o estore; à mão é possível. No máximo a *Posição máxima* (ver [exemplos](#minimum-position-night-position-and-the-slit-in-the-heat)) |
| Percurso de referência após | 4 movimentos | após este número de movimentos sem chegar a um extremo, o movimento seguinte vai primeiro a um extremo, para que a estimativa de posição do módulo não derive; 0 = nunca (ver [Estores que nunca chegam a um extremo](calibration.md#shutters-that-never-reach-an-end)) |
| Proteção contra o calor | ligada | baixar o estore quando o sol incide na janela e está calor |
| Posição de proteção contra o calor | 30 % | posição durante a proteção contra o calor; com os três campos da divisão abaixo, a mais baixa que usa |
| Calor: fechado significa | Fechado | *Fechado* ou *Fresta*: para onde *Fechar acima de* e uma *Posição de proteção contra o calor* de 0 % enviam o estore |
| Parte inferior da janela acima do chão | – | cm (polegadas com as unidades habituais dos EUA); com *Altura da janela* e *Sol dentro da divisão*: a [posição de sombra segue o sol](how-it-works.md#heat-protection) |
| Altura da janela | a da calibração | cm (polegadas com as unidades habituais dos EUA); a altura do vidro |
| Sol dentro da divisão | – | m (pés com as unidades habituais dos EUA); o sol direto pode chegar tão longe sobre o chão |
| Proteção contra o calor a partir de (exterior) | o valor base | substituição para este estore |
| Proteção contra o calor a partir de (divisão) | o valor base | substituição para este estore |
| Dia quente a partir de (previsão) | o valor base | substituição do limite base da previsão; vazio: o valor base |
| Proteção contra o ofuscamento | desligada | baixar o estore quando o sol forte incide na janela, seja qual for a temperatura (ver [Proteção contra o ofuscamento](how-it-works.md#glare-protection)) |
| Posição contra o ofuscamento | 40 % | posição durante a proteção contra o ofuscamento; com os campos da divisão, a mais baixa que usa |
| Ofuscamento a partir de | 70 % | fator solar a partir do qual o sol conta como forte |
| Sensor de luz da fachada | – | só com a fonte de sol *Sensores de luz (lux)*: um sensor de luz nesta janela que decide para este estore se está sol |

O formulário recusa uma cover que não possa ser colocada numa posição, uma cover que já tenha um controlador de
estore, uma *Elevação mínima do sol* que não esteja abaixo da *Elevação máxima do sol*, e uma *Posição mínima*
acima da *Posição máxima*.

**Definições que também são entidades.** *Posição máxima*, *Posição mínima*, *Proteção contra o calor*, *Posição
de proteção contra o calor*, *Proteção contra o ofuscamento*, *Posição contra o ofuscamento* e *Ofuscamento a
partir de* também são entidades do estore (ver [Entidades](entities.md#each-shutter)). O valor nas *Definições*
é o ponto de partida da entidade. Depois de alterar a entidade (um painel, uma automatização), o valor da
entidade é mantido e o formulário deixa de o alterar: a partir daí, altere-o através da entidade.

### Persianas venezianas {#venetian-blinds}

**Experimental.** O suporte para persianas venezianas é novo e não foi testado em muitas persianas. Será
integrado mais a fundo; o [feedback](https://github.com/abroeders/smart-shutter-control/issues) é bem-vindo.

![A segunda página de uma persiana veneziana](images/ha-config-blind.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Lâminas | ligadas | abrir as lâminas conforme definido para cada situação |
| Controlo das lâminas | o que a cover consegue fazer | *Posição de inclinação* (a cover ajusta ela própria as lâminas; o valor por omissão quando consegue) ou *Subida curta* (precisa de abrir e parar) |
| Abertura após a proteção solar | 50 % | com *Posição de inclinação*: após a proteção contra o calor ou o ofuscamento e *Fechar acima de* |
| Duração da subida após a proteção solar | 2,5 s | com *Subida curta*: o mesmo, como o tempo que a persiana sobe, 1–10 s |

Uma persiana não tem *Calor: fechado significa*, fresta nem *Posição de tempestade*: numa tempestade sobe sempre
totalmente.

Com *Lâminas* ligadas, uma página adicional pergunta a abertura nas outras situações, em % de posição de
inclinação ou em segundos (0–10) da subida curta, conforme escolhido em *Controlo das lâminas*. 0 significa
fechado: sem passo de lâminas.

![A página com as aberturas das lâminas](images/ha-config-blind-slats.png)

| Definição | Por omissão | Quando |
|---|---|---|
| Manhã escura | 0 | desde a hora da manhã até o [limiar de luz do dia](#daylight-gate) atingir *Abrir a partir de* (ou a hora de abertura mais tardia) |
| Aberto | 0 | durante o dia |
| Crepúsculo | 0 | durante a fase do crepúsculo |
| Noite | 0 | à noite, no fecho noturno no inverno e em *Fechar abaixo de* |

*Manhã escura* precisa do limiar de luz do dia e de um sensor de luz; sem eles, não faz nada. A operação manual,
um bloqueio, uma tempestade, a geada e os contactos de janela nunca dão um passo de lâminas.

*Exemplo com uma subida curta:* posição de proteção contra o calor 30 %, *Duração da subida após a proteção
solar* 2,5 s. O sol chega à janela: a persiana desce até 30 %, sobe durante 2,5 s e pára, a cerca de 33 %. As
lâminas ficam abertas. Isto não conta como operação manual, e a persiana não é enviada de volta para 30 %. Se as
lâminas não abrirem o suficiente, aumente o tempo; se a persiana subir demasiado, diminua-o.

*Exemplo de uma manhã escura:* hora da manhã 07:00, *Abrir a partir de* 400 lx, *Manhã escura* 1,5 s. Às 07:00
ainda está escuro: a persiana fica em baixo e sobe durante 1,5 s, para que as lâminas fiquem um pouco abertas.
Às 07:45 o nível é atingido e a persiana sobe como de costume.

Com uma subida curta:

- depois de a persiana ter subido, o próprio movimento abriu as lâminas: não se segue nenhum passo;
- quando uma situação pretende uma abertura **maior** na mesma posição, a persiana sobe durante a diferença;
- quando pretende uma **menor**, a posição é enviada outra vez, o que fecha as lâminas, e depois segue-se o passo.

Os valores por omissão são um ponto de partida: experimente-os na sua persiana. Uma calibração mede o curso
completo (não há ponto de elevação nem fresta a encontrar).

### Contactos de janela e porta {#window-and-door-contacts}

Todos os campos são opcionais. Os contactos mantêm o estore afastado de uma porta aberta ou dão uma folga a uma
janela basculante.

![Os Contactos de janela e porta de um estore](images/ha-config-contacts.png)

| Definição | Por omissão | Efeito |
|---|---|---|
| Contacto de aberto | – | binary sensor; ligado significa que a porta ou a janela está aberta |
| Contacto de basculante | – | binary sensor; ligado significa que a janela está basculante |
| Posição anti-bloqueio | 100 % | enquanto aberto, o controlo automático mantém o estore pelo menos tão alto |
| Posição de ventilação | a fresta | enquanto basculante, o controlo automático mantém o estore pelo menos tão alto (%) |

Numa persiana veneziana, defina você mesmo a *Posição de ventilação*: se ficar vazia, usa a posição de fresta,
que uma persiana não tem.

Como se comportam os limites, com uma linha cronológica, está em [Proteção anti-bloqueio e ventilação](how-it-works.md#lockout-and-ventilation).

### Horizonte {#horizon}

![A tabela de Horizonte de um estore](images/ha-config-horizon.png)

Uma tabela com uma linha por ponto: *Direção do sol (°)* (0 a 360) e *Elevação mínima (°)* (0 a 60). O botão
*O sol deixou a janela* adiciona pontos; aqui pode corrigi-los, adicioná-los ou removê-los. Uma direção só pode
aparecer uma vez. Deixe a tabela vazia para não ter horizonte. Ver [Sol na janela](how-it-works.md#sun-on-the-window) e o
[exemplo](#horizon-profile).

### Substituições do horário {#schedule-overrides}

Os mesmos campos do [horário base](#schedule). Todos os campos estão vazios ou em *Herdar* por omissão: o
estore segue então o horário base, cujo valor é mostrado por baixo do campo. Preencha um valor para substituir
essa definição. *Repor o horário base* limpa todas as substituições do estore.

O sensor *Próxima ação* tem um atributo `overrides` que lista o que o estore substitui.

### Luz do dia (substituições) {#daylight-overrides}

![As substituições de luz do dia de um estore](images/ha-config-shutter-daylight.png)

O [limiar de luz do dia](#daylight-gate) por estore, em duas páginas. **Sensor de luz**: um sensor próprio para
este estore (por exemplo na sua própria janela); vazio significa o sensor base. Sem um sensor de luz em lado
nenhum, a segunda página não é oferecida. **Luz do dia (substituições)**: *Usar luz do dia* (herdar, ligado ou
desligado) e todos os níveis da página base. Vazio ou *Herdar* segue as definições base, cujo valor é mostrado
por baixo do campo.

## Exemplos {#examples}

Exemplos práticos das definições mais difíceis de acertar. Os estores são inventados:
`cover.living_room`, `cover.bedroom`.

### Orientação da janela, inclinação e elevações do sol {#window-direction-tilt-and-sun-elevations}

A **orientação da janela** é a direção para onde o vidro está virado: olhe para fora da janela, a leitura da
bússola à sua frente é a orientação. Encoste uma aplicação de bússola ao vidro, na horizontal, com a borda
superior a apontar para fora.

| A janela de `cover.living_room` está virada a | Orientação da janela |
|---|---|
| nordeste | 45° |
| sul | 180° |
| um pouco a oeste do sul (20°) | 200° |
| sudoeste | 225° |

O sol conta como **na janela** quando o seu ângulo de incidência está abaixo do *Maior ângulo de incidência*
(85°). Para uma janela a sul (180°) com o vidro vertical:

| Azimute do sol | Elevação do sol | Ângulo de incidência | Na janela? |
|---|---|---|---|
| 150° | 30° | 41° | sim |
| 255° | 20° | 76° | sim |
| 265° | 20° | 85,3° | não, logo a seguir ao limite |
| 270° (oeste exato) | 10° | 90° | não: o sol está no plano do vidro |

Uma **janela de telhado** numa vertente a sul com 40° de inclinação tem *Orientação da janela* 180° e *Inclinação
da janela* 40°. O sol com azimute 180° e elevação 50° incide então diretamente no vidro (0°). (Uma janela com
uma inclinação diferente de 90° usa as posições fixas de proteção contra o calor e contra o ofuscamento: a
geometria da divisão abaixo só funciona com vidro vertical.)

A **Elevação mínima do sol** e a **Elevação máxima do sol** bloqueiam o sol pela altura:

- O telhado da casa do vizinho chega a 12° acima do horizonte visto da janela: defina a *Elevação mínima do
  sol* como 12. Um sol abaixo de 12° não está na janela, por isso a proteção contra o calor não começa para ele.
- A varanda por cima da janela mantém o sol afastado do vidro assim que este passa dos 55°: defina a *Elevação
  máxima do sol* como 55.

Para um obstáculo que é alto numa direção e baixo noutra, use o [horizonte](#horizon-profile).

### Posição máxima {#maximum-position}

`cover.bedroom` tem uma *Posição máxima* de 80 %, porque o estore é travado por uma planta no peitoril quando
está totalmente aberto. Então:

| O que pede uma posição | Resultado |
|---|---|
| o horário, *Posição aberta* 100 % | 80 % |
| proteção contra o calor, *Posição de proteção contra o calor* 30 % | 30 % (o máximo só limita para cima) |
| o horário fecha o estore (noite, 0 %) | 0 %: o fecho nunca é limitado |
| arrasta o cartão ou prime abrir na cover | 100 %: à mão pode ir mais longe |
| a ação `set_lock` com `force_open` | 100 %: uma ordem explícita |
| um contacto de porta aberta com *Posição anti-bloqueio* 100 % | 100 %: a segurança vem primeiro |
| um contacto de janela basculante com *Posição de ventilação* 90 % | 80 %: o conforto fica dentro do máximo |
| tempestade | 0 %: abaixo de 100 % o estore fecha numa tempestade, porque não há um extremo aberto seguro |

### Posição mínima, posição noturna e a fresta com calor {#minimum-position-night-position-and-the-slit-in-the-heat}

Três formas de impedir que um estore feche completamente. O Home Assistant só mostra uma cover como *fechada*
a 0 %, por isso um estore com mínimo nunca está *fechado* (ver a [FAQ](faq.md#why-does-the-shutter-never-show-closed)).

**Posição mínima.** `cover.bedroom` tem uma *Posição mínima* de 25 %: fica uma abertura para um pouco de luz e
para o gato no peitoril.

| O que pede uma posição | Resultado |
|---|---|
| o horário, noite (0 %) | 25 % |
| *Fechar acima de* atingido, ou proteção contra o calor com 0 % | 25 % |
| a fresta da manhã | 25 %: o mínimo é a abertura real, em vez da fresta do módulo |
| proteção contra o calor, *Posição de proteção contra o calor* 30 % | 30 %: o mínimo só limita para baixo |
| um contacto de porta com *Posição anti-bloqueio* 100 % | 100 %: a segurança vem primeiro |
| arrasta o cartão ou prime fechar na cover | 0 %: à mão pode ir mais longe |
| a ação `set_lock` com `force_closed` | 0 %: uma ordem explícita |
| tempestade | 0 % ou 100 %: numa tempestade só os extremos são seguros, o mínimo não se aplica |
| geada | não se move |

Com uma *Posição máxima* de 20 % e uma *Posição mínima* de 25 %, ganha o máximo (20 %). O formulário recusa essa
combinação; baixar o máximo através da sua entidade abaixo do mínimo é aceite e dá o mesmo resultado.

**Posição noturna.** O horário vai para uma posição à noite em vez de fechar: *Posição noturna* 25 % (ou
*Fresta noturna* ligada, que vai para a fresta; a percentagem é então ignorada). A proteção contra o calor de
dia ainda pode fechar totalmente o estore. O modo de inverno (*fechado todo o dia*) e *Fechar abaixo de*
mantêm-no fechado. Com uma *Posição mínima*, a noite vai para a mais alta das duas.

| Definições | Noite | Proteção contra o calor de dia |
|---|---|---|
| por omissão | fechado | como definido |
| *Posição noturna* 25 % | primeiro fechado, depois 25 % | como definido, pode fechar totalmente |
| *Fresta noturna* ligada | primeiro fechado, depois a fresta | como definido |
| *Posição mínima* 25 % | primeiro fechado, depois 25 % | também não abaixo de 25 % |

*Fechado primeiro:* quando a fase da noite move um estore para uma posição acima de 0 %, primeiro fecha
totalmente, espera que a cover tenha chegado e só depois vai para a sua posição. O módulo corrige assim a sua
estimativa de posição no extremo fechado todas as noites, por isso a posição noturna não pode fazer a calibração
derivar. Acrescenta apenas a distância da posição ao extremo e o regresso. O estore vai diretamente para a sua
posição quando um contacto de porta ou janela o mantém levantado (proteção anti-bloqueio, ventilação), quando já
está lá, e durante a geada, uma pausa manual ou um bloqueio.

**Fresta com calor.** *Calor: fechado significa* = *Fresta* envia *Fechar acima de* e uma *Posição de proteção
contra o calor* de 0 % para a fresta (barra no peitoril, lâminas afastadas) em vez de totalmente fechado. Uma
*Posição de proteção contra o calor* acima de 0 %, o limite de frio, o modo de inverno, a noite e a proteção
contra o ofuscamento não são alterados. Com uma *Posição mínima* acima de 0, a fresta passa a ser o mínimo.

### Profundidade de sombra e geometria da divisão {#shading-depth-and-room-geometry}

A proteção contra o calor e contra o ofuscamento vão normalmente para uma posição fixa (*Posição de proteção
contra o calor*, *Posição contra o ofuscamento*). Com três medidas da divisão, descem apenas o necessário. A
sala de estar: o vidro começa 90 cm acima do chão (*Parte inferior da janela acima do chão* 90), tem 150 cm de
altura (*Altura da janela* 150), e o sol direto pode chegar 2 m para dentro da divisão (*Sol dentro da divisão*
2), por exemplo até ao sofá. A *Posição de proteção contra o calor* é 30 %. Para uma janela a sul e o sol mesmo
à sua frente:

| Elevação do sol | Posição que mantém o sol dentro de 2 m | Usada (arredondada para baixo a 10 %, pelo menos 30 %) |
|---|---|---|
| 25° | 2 % | 30 % |
| 30° | 17 % | 30 % |
| 40° | 52 % | 50 % |
| 45° | 73 % | 70 % |
| 50° | 99 % | 90 % |
| 55° | 100 % | 100 % (o estore fica aberto) |

O sol que entra na diagonal faz um caminho mais longo até ao chão: a uma elevação de 40° com o sol 45° para o
lado, a posição é 98 %, usada 90 %. A posição muda no máximo uma vez por 15 minutos. A fórmula está em
[Como funciona](how-it-works.md#heat-protection).

### Perfil do horizonte {#horizon-profile}

Edifícios e árvores bloqueiam um sol baixo a alturas diferentes por direção. Numa tarde limpa, quando o sol
desaparece atrás de algo enquanto a proteção contra o calor ou o ofuscamento mantém o estore em baixo, prima o
botão *O sol deixou a janela*. A direção do sol e a sua elevação (mais 0,1°) passam a ser um ponto. Digamos que
regista dois pontos em duas tardes: direção 200° a uma elevação de 25,0° (uma árvore alta) e direção 230° a
12,0° (um telhado mais baixo). A *Elevação mínima do sol* é 0°:

| Direção do sol | Horizonte usado | Porquê |
|---|---|---|
| 184° | nenhum (0°) | mais de 15° antes do primeiro ponto |
| 185° | 25,0° | o primeiro ponto mantém-se 15° antes de si próprio |
| 200° | 25,0° | o ponto |
| 215° | 18,5° | a meio caminho entre os dois pontos: 25 − (25 − 12) × 15 / 30 |
| 230° a 245° | 12,0° | o último ponto mantém-se 15° mais além |
| 246° | nenhum (0°) | mais de 15° depois do último ponto |

Conta o mais alto entre o horizonte e a *Elevação mínima do sol*: com uma *Elevação mínima do sol* de 15°, o sol
na direção 235° precisa de mais de 15°, não de 12°. Um novo ponto a menos de 3° de direção de um existente
substitui-o. *Reconfigurar → Horizonte* mostra a tabela para o corrigir.
