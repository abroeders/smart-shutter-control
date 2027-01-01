<!-- source: 913369877a87 -->
# Como funciona {#how-it-works}

A cada minuto, e sempre que uma entrada muda, a integração decide para cada estore onde ele deve estar, e
só o move quando isso muda.

## Regras e prioridades {#rules-and-priorities}

Cada regra pode propor uma posição. Ganha a primeira proposta por prioridade; os *limites* (caps) podem
baixá-la; uma proposta *final* não é alterada pelas regras inferiores.

| Prioridade | Regra | Propõe |
|---|---|---|
| 10 | tempestade | totalmente aberto ou totalmente fechado (final) |
| 11 | geada | não mover (final) |
| 12 | bloqueio | manter, totalmente aberto ou totalmente fechado, conforme definido por uma automatização (final) |
| 15 | limites de temperatura | fechado acima de *Fechar acima de* ou abaixo de *Fechar abaixo de* (final) |
| 20 | pausa manual | deixar o estore onde foi colocado (final) |
| 30 | dormir até mais tarde | fechado durante as fases de fresta e de dia |
| 40 | proteção contra o calor | no máximo a posição de sombra (limite) |
| 41 | proteção contra o ofuscamento | no máximo a posição contra o ofuscamento (limite) |
| 50 | inverno | fechado todo o dia com frio severo; ao anoitecer, nunca subir um estore fechado (limite) |
| 60 | horário | a posição da fase atual |

Com o interruptor *Controlo automático (todos os estores)* desligado, nenhuma regra é consultada (tempestade
incluída): o *Motivo* é *Controlo automático em pausa* e nada se move por si.

Depois, a **posição máxima** limita todos os destinos automáticos (exceto fechar totalmente). O sensor
*Motivo* indica que regra decidiu; o seu atributo `decision` lista o que **cada** regra disse, por ordem de
prioridade: a posição que propôs (`target`, `cap` ou `final`), se essa foi a que decidiu (`applied`), ou porque
não propôs nada (`why` com `values`), por exemplo:

```yaml
- {rule: heat, priority: 40, result: none, why: too_cold, values: {outdoor: 9.5, limit: 22}}
- {rule: glare, priority: 41, result: cap, position: 40, applied: true, why: bright,
   values: {factor: 100, limit: 55}}
```

Códigos: `off`, `night`, `below_horizon`, `above_overhang`, `not_facing` (o sol não está em frente à
janela), `not_sunny`, `too_cold`, `waiting` / `leaving` (segundos até o atraso terminar), `bright` /
`not_bright` (fator solar em relação a *Ofuscamento a partir de*), `not_day`, `phase`, `calm`, `no_frost`, `within_limits`,
`no_pause`, `not_cold`, `locked` / `unlocked` (a regra de bloqueio), e para os limites das portas (listados como
`contacts`, antes de todas as regras) `opened`, `opened_hold`, `tilted`, `tilted_hold` e `contacts_closed`. O cartão mostra a lista em **Porquê?**. O atributo não é registado no
histórico (muda em cada avaliação).

![Um cartão de estore com a lista de decisão aberta: a proteção contra o calor limita os 100 % do dia a 30 %](images/card-why.png)

**Só move nas mudanças.** O destino do horário é enviado quando começa uma fase, quando uma definição muda, ou
quando termina uma regra superior. Um estore movido a meio de uma fase fica onde está até à fase seguinte.

### Que regra ganha (exemplos) {#which-rule-wins-examples}

As regras são consultadas a partir do topo; a primeira com um destino decide, os limites só o baixam.
`cover.living_room` tem *Posição máxima* 100 %, *Posição de proteção contra o calor* 30 %, *Posição contra o
ofuscamento* 40 %. As 22:00 é noite (destino 0 %), a fase de dia pretende 100 %.

| Situação | Propostas | Resultado | *Motivo* |
|---|---|---|---|
| Dia, sol e 30 °C, sol na janela | calor: limite 30 %, horário: 100 % | 30 % | proteção contra o calor |
| O mesmo, e sol forte (ofuscamento 40 %) | limite do calor 30 %, limite do ofuscamento 40 % | 30 %: o limite mais baixo | proteção contra o calor |
| O mesmo, e uma tempestade (modo *mais próximo*) | tempestade (final): os outros pretendem 30 %, abaixo de 50 → extremo fechado | 0 % | tempestade |
| Tempestade, e os outros pretendem 100 % (sem sol) | tempestade: 100 é pelo menos 50 → extremo aberto | 100 % | tempestade |
| Prime o interruptor de parede às 10:00 a meio de uma fase de calor | pausa manual (final) | fica onde o colocou até à fase seguinte | manual |
| 10:00, bloqueio *Forçar abertura* definido por uma automatização, sol e calor | bloqueio (final) | 100 % | bloqueado |
| O mesmo bloqueio, e geada | geada (final, vem primeiro) | não se move | geada |
| Fechar abaixo de 5 °C, exterior 3 °C, abre o estore à mão | limites de temperatura (15) antes do manual (20) | fechado outra vez em segundos | limites de temperatura |
| Dia, sem sol, 15 °C, dormir até mais tarde ativo | dormir até mais tarde 0 % | 0 % até à hora do dormir até mais tarde | dormir até mais tarde |
| Dia, limite do calor 30 %, *Posição máxima* 80 % | limite do calor 30 %; o máximo só limita para cima | 30 % | proteção contra o calor |
| O dia pretende 100 %, *Posição máxima* 80 % | horário 100 % | 80 % | horário |
| Noite, *Posição mínima* 25 % | horário 0 % | 25 %, depois de primeiro fechar totalmente | horário |
| *Fechar acima de* atingido, *Calor: fechado significa* = *Fresta* | limite de temperatura (final), fresta | a fresta | limite de calor |
| Porta aberta, *Posição anti-bloqueio* 100 %, limite do calor 30 % | limite após as regras | 100 % | proteção anti-bloqueio |
| Janela basculante, *Posição de ventilação* 50 %, limite do calor 30 % | o limite após as regras sobe 30 → 50 | 50 % | ventilação |

Um limite inferior de um contacto só **sobe**: com o estore a 30 % e uma posição de ventilação de 20 %, nada se
move. Um limite superior só baixa: um estore que já está a 20 % não é subido para 30 % pela proteção contra o calor.

```mermaid
flowchart LR
  I["entradas: hora, sol, FV ou lux, temperaturas, vento"] --> R["regras por prioridade"]
  R --> L["posição mínima e máxima"]
  L --> C["calibração: posição real → posição do módulo"]
  C --> M["cover.set_cover_position, só quando o destino muda;<br/>totalmente aberto/fechado por cover.open_cover / close_cover"]
```

## O dia de um estore {#the-day-of-a-shutter}

```mermaid
stateDiagram-v2
    state "Noite" as Night
    state "Fresta" as Slit
    state "Dia" as Day
    state "Crepúsculo" as Dusk
    [*] --> Night
    Night --> Slit: hora da fresta (dia útil ou fim de semana)
    Slit --> Day: hora de abertura
    Night --> Day: hora de abertura (sem fase de fresta)
    Day --> Dusk: pôr do sol + minutos do crepúsculo
    Dusk --> Night: pôr do sol + minutos de fecho, dentro de não antes / não depois
    Day --> Night: (sem fase de crepúsculo)
```

Os fins de semana e feriados usam as horas de fim de semana. Com *Não antes do nascer do sol*, a manhã espera
pelo sol. O nascer e o pôr do sol são calculados a partir da localização do seu Home Assistant.

### Limiar de luz do dia {#daylight-gate}

Com o [limiar de luz do dia](configuration.md#daylight-gate), as mudanças da manhã, do crepúsculo e da noite
esperam pelo nível de luz de um sensor exterior. A hora prevista é o momento mais cedo; a mudança acontece
quando o nível se manteve durante o tempo de espera, e o mais tardar em *Abrir não depois de* ou *Fechar não
depois de*.

```mermaid
stateDiagram-v2
    state "À espera" as Waiting
    state "Libertado" as Released
    state "Hora limite" as Fallback
    [*] --> Waiting: hora prevista atingida
    Waiting --> Released: nível mantido durante o tempo de espera
    Waiting --> Fallback: hora mais tardia atingida
    Released --> [*]: dia seguinte
    Fallback --> [*]: dia seguinte
```

Depois de libertada, uma mudança fica libertada nesse dia: o nível de luz deixa de ser consultado. Sem um
sensor de luz, com um sensor ilegível na hora mais tardia, ou com o limiar desligado, o horário corre como sempre.

### Posição noturna e percurso de referência {#night-position-and-reference-run}

A fase da noite vai para a *Posição noturna* (0 % = fechado), para a fresta com *Fresta noturna*, ou para a
*Posição mínima* quando esta é mais alta. Acima de 0 %, o estore primeiro fecha totalmente (*fechado primeiro*),
para que o módulo corrija a sua estimativa de posição todas as noites.

Um módulo executa posições intermédias com a sua própria estimativa do tempo de curso e só a corrige num
extremo. A integração conta os comandos de posição desde a última vez que o estore chegou a um extremo (também
à mão, ou pelos botões do próprio módulo). Após *Percurso de referência após* movimentos (4 por omissão), o
movimento automático seguinte vai primeiro a um extremo e só depois à sua posição. O extremo é o de percurso
mais curto; o extremo aberto é excluído abaixo de uma *Posição máxima* de 100 % (algo pode bloquear o estore), e
o extremo fechado enquanto um contacto de porta ou de janela basculante o mantém levantado. Não durante a geada,
uma pausa manual, um bloqueio `hold` ou a calibração; uma tempestade vai a um extremo de qualquer forma. O
sensor *Motivo* do cartão mostra `reference_run` enquanto um decorre. Ver
[Estores que nunca chegam a um extremo](calibration.md#shutters-that-never-reach-an-end).

## Sol na janela {#sun-on-the-window}

A integração calcula a posição do sol (algoritmo NOAA, cerca de 0,1°) e o ângulo de incidência `i` entre o sol
e a normal exterior da janela:

```
cos i = sin α · cos β + cos α · sin β · cos(γ − A)
```

com a elevação do sol `α`, o azimute do sol `γ`, a orientação da janela `A` e a inclinação da janela `β`. O sol
está **na janela** quando está acima do horizonte, entre a elevação mínima e a máxima do sol do estore, e `i`
está abaixo do maior ângulo de incidência (85°).

**Horizonte.** Edifícios e árvores bloqueiam um sol baixo a alturas diferentes em direções diferentes. Prima o
botão *O sol deixou a janela* (no dispositivo do estore, ou no cartão enquanto a proteção contra o calor ou o
ofuscamento baixou o estore) no momento em que o sol desaparece atrás de algo: a direção e a elevação atuais do
sol passam a ser um ponto do horizonte da janela, e o sol deixa de estar na janela de imediato. Um ponto a menos
de 3° de direção substitui um mais antigo. Entre pontos o horizonte é interpolado; os pontos mais extremos
mantêm-se 15° mais além; fora disso só se aplica a *Elevação mínima do sol*. Conta o mais alto dos dois. Veja e
edite os pontos em *Reconfigurar → Horizonte*.

## Está sol? {#is-it-sunny}

O controlador base usa **uma** fonte de sol: potência FV ou sensores de luz (lux), nunca ambas.

Ambas são uma medida direta da luz solar, mas o seu valor com céu limpo depende dos painéis ou do local onde
está o sensor. A integração **aprende-o**: o céu é dividido em células de posição do sol (10° × 5°) e, para cada
célula, guarda o valor diário alto (percentil 95) dos últimos 30 dias. O **fator solar** é o valor atual como
proporção dessa referência. Sol a partir de 60 %, deixa de haver sol abaixo de 45 %.

Até uma célula ter 7 dias de histórico:

| Fonte de sol | Então |
|---|---|
| Potência FV | uma curva aproximada de céu limpo a partir da potência de pico FV, se definida |
| Sensores de luz | sol a partir de um limite fixo (30 000 lx), sem sol abaixo de 80 % dele |

A curva FV aproximada usa o ângulo de incidência do sol nos painéis (*Inclinação dos painéis* e *Orientação dos
painéis*), por isso espera-se que um sol baixo de inverno em painéis inclinados dê muito mais do que em painéis
planos. Só modela a luz solar direta; com o sol baixo, a maior parte da potência FV é luz difusa, por isso a
curva nunca desce abaixo do seu valor para painéis planos com o sol a **10°**. Enquanto a referência é recente,
a condição da entidade de meteorologia participa: abaixo de 10° decide ela (`sunny` ou `partlycloudy`: sol), e a
partir de 10° um céu que não está limpo (`cloudy`, `rainy`, `fog`, …) veta o sol forte. O fator continua a ser
mostrado; `source` é então `pv_peak_weather`. Um dia cinzento não conta, portanto, como sol forte. Os atributos
`learned_days` e `learned_days_needed` do fator solar mostram até que ponto a célula atual foi aprendida.

Sem valores (ou sem uma fonte de sol), usa a condição da entidade de meteorologia e, não havendo, apenas a geometria.

### Aprendizagem (as primeiras semanas) {#learning-the-first-weeks}

A integração **treina-se sozinha** na sua instalação: não sabe de antemão quanta potência FV ou luz os seus
sensores dão com céu limpo. Aprende-o a partir dos valores que vê, por célula do céu.

- Uma célula passa a ser de confiança após **7 dias** com dados. Uma célula só recebe dados enquanto o sol está
  nela, por isso as células do meio-dia são aprendidas primeiro, as do início da manhã e do fim da tarde mais
  tarde, e as posições do sol de outra estação só nessa estação: a aprendizagem continua ao longo do ano.
- Cada célula guarda os **últimos 30 dias**, por isso a referência acompanha as estações, painéis sujos ou
  limpos, uma árvore que cresceu ou foi cortada, ou painéis adicionais.
- Até uma célula ser aprendida, a integração usa a curva aproximada da *Potência de pico FV* (ou o limite fixo
  em lux) e, a partir de 10°, a condição da entidade de meteorologia (ver acima). O sensor *Fator solar* mostra
  qual: o atributo `source` é `pv_peak` ou `pv_peak_weather` (sensores de luz: `lux_limit`) durante a
  aprendizagem, `learned` (sensores de luz: `lux_learned`) depois; `learned_days` e `learned_days_needed`
  mostram até que ponto a célula atual está.
- A temperatura exterior média de 24 horas do modo de inverno começa na instalação: no primeiro dia cobre as
  horas desde então.

O que fazer durante a aprendizagem:

- Indique a *Potência de pico FV* dos painéis (ver [Configuração](configuration.md#sources)), a *Inclinação dos
  painéis*, a *Orientação dos painéis* e uma entidade de meteorologia: quanto melhor a curva aproximada, melhores
  as primeiras semanas.
- Não afine *Sol a partir de* nem *Ofuscamento a partir de* com base no que acontece na primeira semana: olhe
  outra vez quando `source` for `learned` para as horas do dia que interessam.
- Nada se perde numa atualização ou reinício: os valores aprendidos são guardados. Remover o controlador base
  recomeça a aprendizagem.

Exemplo: instalada a 1 de março, `cover.living_room` está virada a sul. As células à volta do meio-dia têm os
seus 7 dias por volta de 8 de março. Uma célula da manhã por onde o sol passa meia hora por dia em dias limpos
também tem 7 dias de dados nessa altura. A integração conta dias com dados, não dias de sol: os dias cinzentos
quase não baixam a referência, porque esta é o valor alto (percentil 95) dos dias. Uma célula aprendida numa
semana sem nenhum céu limpo começa demasiado baixa e corrige-se nos dias limpos seguintes. O sol está mais alto
todas as semanas na primavera, por isso em maio o sol do meio-dia está em células onde nunca esteve em março:
essas aprendem-se em maio.

**Sensores de luz:** conta o mais alto dos sensores do controlador base. Um estore pode ter o seu próprio
**sensor de luz da fachada**; esse sensor decide então para esse estore, com a sua própria referência aprendida.
Muitos sensores de movimento medem apenas até alguns milhares de lux e não distinguem sol de nuvem clara: a
página de fontes mostra o valor mais alto de cada sensor nos últimos 30 dias.

### Fator solar e limiar de ofuscamento: exemplos {#sun-factor-and-glare-threshold-examples}

**Referência aprendida (FV).** `sensor.pv_power` atingiu 4 000 W nos dias mais limpos à volta desta posição do
sol (a referência). Então:

| `sensor.pv_power` | Fator solar | Sol? |
|---|---|---|
| 1 600 W | 40 % | não |
| 2 400 W | 60 % | sim, a partir daqui |
| 2 000 W | 50 % | ainda sim (o estado de sol mantém-se até 45 %) |
| 1 700 W | 42 % | não, abaixo de 45 % (1 800 W) |
| 2 800 W | 70 % | sim; com *Ofuscamento a partir de* 70 %, a proteção contra o ofuscamento começa |
| 2 200 W | 55 % | ainda ofuscamento (mantém-se até 15 pontos abaixo de *Ofuscamento a partir de*) |
| 2 000 W | 50 % | o ofuscamento termina |

**Referência recente, potência de pico FV.** Com 5 kWp, painéis a 35° virados a sul e o sol a uma elevação de
55° exatamente a sul, o sol incide diretamente nos painéis: a curva aproximada espera 0,8 × 5 000 W = 4 000 W.
Sol a partir de 2 400 W. Um céu cinzento da entidade de meteorologia continua a vetá-lo a partir de 10° de elevação.

**Referência recente, sensor de luz.** O limite fixo de 30 000 lx corresponde a uma referência de 50 000 lx.
35 000 lx é 70 %, por isso atinge justamente *Ofuscamento a partir de* 70 %; sol a partir de 30 000 lx, sem sol
abaixo de 24 000 lx.

Aumente *Ofuscamento a partir de* (80 %) se o estore baixar por uma luz que não o incomoda; diminua-o (50 %) para
reagir mais cedo.

## Proteção contra o calor {#heat-protection}

Quando o sol está na janela, está sol e está calor (temperatura exterior ou da divisão igual ou acima do
limite), o estore desce para a sua posição de proteção contra o calor após 5 minutos. Volta a subir 20 minutos
depois de uma destas condições deixar de se verificar, ou de imediato quando o sol já passou a janela. As
nuvens passageiras não o fazem subir e descer.

A proteção contra o calor também começa quando não há temperatura exterior nem da divisão disponível (conta
como calor). Após um reinício, um estore cujas condições já se verificam vai de imediato para a posição de
proteção contra o calor, sem os 5 minutos. A pausa manual, o dormir até mais tarde e o bloqueio sobrevivem a um reinício.

**Dia quente.** Com uma entidade de meteorologia, a integração lê o máximo de hoje a partir da sua previsão
diária no arranque (também quando a entidade de meteorologia passa a existir) e a cada 30 minutos. Quando
atinge *Dia quente a partir de (previsão)* (28 °C; um estore pode usar o seu próprio valor), a proteção contra o
calor deixa de esperar pela temperatura exterior ou da divisão: num dia assim o estore desce assim que o sol está
na janela e há sol, após os mesmos 5 minutos, mesmo numa manhã fresca. Vazio nas opções base desliga isto; sem
uma entidade de meteorologia ou uma previsão diária, nada muda.

**Posição de sombra a partir do sol.** Com *Parte inferior da janela acima do chão*, *Altura da janela* (ou a
da calibração) e *Sol dentro da divisão* definidos, a proteção contra o calor e contra o ofuscamento baixam o
estore apenas o necessário para manter o sol direto dentro dessa profundidade sobre o chão. Para uma janela
vertical, com a elevação do sol `e` e `γ` o ângulo horizontal do sol em relação à normal da janela, o ângulo de
perfil é `tan φ = tan e / cos γ`; a luz que passa pela parte de cima de uma abertura `o` acima da margem inferior
do vidro `s` chega a `(s + o) / tan φ` para dentro da divisão, logo

```
o = depth · tan φ − s          position = 100 · o / window height
```

A posição é arredondada para baixo a 10 %, nunca abaixo da *Posição de proteção contra o calor* / *Posição
contra o ofuscamento* fixa, e muda no máximo uma vez por 15 minutos. Um sol alto de verão deixa assim a maior
parte da janela aberta; um sol baixo fecha-a até à posição fixa. Uma janela inclinada mantém a posição fixa. O
*Sol na janela* mostra a posição calculada como `shading_from_depth`.

## Proteção contra o ofuscamento {#glare-protection}

A proteção contra o calor precisa de calor; um sol baixo de inverno pode ofuscar num dia frio. A **proteção
contra o ofuscamento** (interruptor por estore, desligado por omissão) baixa o estore para a sua **posição contra
o ofuscamento** após 5 minutos quando:

- o sol está **nesta janela** (a mesma orientação da janela, inclinação, maior ângulo de incidência e elevações
  do sol que a proteção contra o calor), por isso uma janela a norte nunca reage a um sol a sul;
- o sol é **forte**: o fator solar (potência FV ou luz como proporção do seu valor com céu limpo, ou o fator do
  próprio sensor de luz da fachada) está igual ou acima de *Ofuscamento a partir de* (70 %). Sem um fator solar,
  decide *Sol*;
- é a fase de **dia** do horário (não fresta, crepúsculo nem noite).

Não olha para a temperatura e também atua no inverno. Depois de em baixo, fica até o fator solar estar 15
pontos abaixo de *Ofuscamento a partir de*; sobe 20 minutos depois de uma condição deixar de se verificar, de
imediato quando o sol sai da janela ou a fase de dia termina. Com a proteção contra o calor também ativa, ganha
a posição mais baixa.

## Operação manual {#manual-operation}

Uma mudança de posição que a integração não enviou é **manual**: um interruptor de parede, um comando, a
aplicação do módulo, ou as próprias entidades cover e *Abertura* da integração. Com um sensor de potência do
motor, um movimento manual é visto em menos de um segundo. Isto vale também enquanto a própria integração está
a mover o estore: premir o interruptor contra a direção de um movimento automático, ou pará-lo a meio (com um
sensor de potência), conta como manual, e a integração não envia a sua posição outra vez. Então:

| Após uma ação manual | Efeito |
|---|---|
| pausa até à próxima fase (por omissão) | o controlo automático deixa o estore em paz até à próxima mudança de fase |
| pausa durante algum tempo | … durante *Pausa após uma ação manual* (120 min) |
| ignorar | sem pausa |

O controlo automático **retoma**:
- quando a pausa termina (o estore move-se então para a posição pretendida);
- com o botão *Retomar o controlo automático*, ou ligando *Controlo automático*: o estore move-se de imediato;
- quando move o estore à mão para a posição que o controlo automático pretende de qualquer forma.

Uma ação manual também termina o dormir até mais tarde. A tempestade continua a atuar durante uma pausa, tal
como os limites de temperatura (vêm antes da pausa).

**Exemplos** para `cover.living_room`, com a *pausa até à próxima fase* por omissão. A fase de dia começa às
07:00, o crepúsculo às 20:00:

| Hora | O que acontece | Resultado |
|---|---|---|
| 09:00 | fecha o estore no interruptor de parede | em pausa; a proteção contra o calor e o horário deixam-no em paz |
| 15:00 | ainda em pausa, o sol está na janela e estão 30 °C | fica fechado; sem movimento por calor |
| 20:00 | começa a fase de crepúsculo | a pausa acaba; o estore move-se para a posição do crepúsculo |

Com *pausa durante algum tempo* (120 min), o mesmo interruptor às 09:00 devolve o controlo às 11:00: o estore
move-se então para o que é pretendido. Com *ignorar* não há pausa nenhuma: a avaliação seguinte (em segundos)
envia outra vez a posição pretendida, por isso o estore volta quase de imediato. Use-o se quiser que o
interruptor de parede apenas dê um toque, e não uma ordem que se sobreponha.

Se às 09:00 a posição pretendida for 100 % e abrir o estore a 100 % à mão, a pausa termina de imediato (fez o
que o controlo automático pretende).

## Bloqueios {#locks}

Uma automatização pode bloquear um estore com a [ação](actions.md) `smart_shutter_control.set_lock`, ou pode
definir o seletor *Bloqueio* do estore. O bloqueio é uma regra própria e, enquanto está ligado, decide por tudo
o que está abaixo dele. Os modos:

| Modo | O estore |
|---|---|
| *Manter* | não é movido pela integração; fica onde está |
| *Forçar abertura* | vai totalmente aberto (100 %), também acima da *Posição máxima*: uma ordem explícita, como a operação manual |
| *Forçar fecho* | vai totalmente fechado (0 %) |
| *Nenhum* | não está bloqueado |

**Ordem.** A tempestade vem primeiro, depois a geada, depois o bloqueio: numa tempestade o estore vai para a
posição de tempestade e na geada não se move, diga o bloqueio o que disser; o bloqueio volta a aplicar-se quando
terminam. Os limites de temperatura, a pausa manual, o dormir até mais tarde, a proteção contra o calor e contra
o ofuscamento, o inverno e o horário não são usados enquanto o bloqueio está ligado.

**Limites das portas.** Os limites de proteção anti-bloqueio e de ventilação aplicam-se depois das regras (ver
abaixo): um estore em *Forçar fecho* é mesmo assim subido para a sua posição anti-bloqueio ou de ventilação
enquanto a porta está aberta ou a janela está basculante, e volta a fechar depois. O *Motivo* é então
*Proteção anti-bloqueio* ou *Ventilação*.

**Como termina um bloqueio.**

- A sua duração passou (um bloqueio definido sem duração dura até ser terminado).
- A ação com o modo *Nenhum*, ou o seletor definido como *Nenhum*.
- Qualquer ação manual nesse estore (interruptor de parede, comando, aplicação, ou a própria entidade cover ou
  de abertura da integração): o bloqueio termina e segue-se o habitual [tratamento manual](#manual-operation).
- O botão *Retomar o controlo automático*, que também termina uma pausa manual.

Quando um bloqueio termina, o estore move-se para o que o controlo automático pretende. Um novo bloqueio
substitui o que está ligado, com o seu modo e hora de fim. Com o interruptor *Controlo automático* do estore
desligado, ou *Controlo automático (todos os estores)* desligado, nada se move; o bloqueio é mantido e volta a
aplicar-se quando o controlo regressa, a menos que tenha expirado. Um bloqueio e a sua hora de fim sobrevivem a
um reinício. Enquanto o assistente de calibração corre, o bloqueio espera.

O sensor *Motivo* mostra *Bloqueado*, e o rasto da decisão indica qual o modo.

**Exemplos.** `cover.living_room` tem um horário diário e proteção contra o calor:

| A automatização define | Às 14:00, com sol e 30 °C | Resultado |
|---|---|---|
| `hold`, 120 minutos, às 13:00 | a proteção contra o calor pretende 30 % | o estore fica onde está até às 15:00; depois move-se para 30 % |
| `force_open`, sem duração | desceria | 100 % até o bloqueio ser definido como `none` |
| `force_closed` durante 60 minutos (filme) | – | 0 % até a hora terminar; depois o que as regras pretendem |
| `hold`, e depois prime o interruptor de parede | – | o bloqueio termina; segue-se a habitual pausa manual |
| `hold` enquanto o vento está acima do limite | a tempestade decide | o estore vai para a posição de tempestade; o hold volta a aplicar-se após a tempestade |

## Proteção anti-bloqueio e ventilação {#lockout-and-ventilation}

Um contacto de aberto sobe de imediato o estore para a sua posição anti-bloqueio e mantém-no aí enquanto a porta
ou janela está aberta. Uma pausa manual em curso termina, mas um movimento manual enquanto está aberta é
respeitado. Numa tempestade, o limite anti-bloqueio significa totalmente aberto, e pode ir acima da posição
máxima. Aberto e basculante em simultâneo usam o limite anti-bloqueio.

Um contacto de basculante mantém o estore na posição de ventilação, ou na fresta quando a *Posição de
ventilação* está vazia. A ventilação é conforto: a posição máxima e a tempestade continuam a aplicar-se.

Nada se move durante a geada (o estore pode estar congelado), durante a calibração, com o interruptor
*Automático* do estore desligado ou com toda a integração em pausa. Um contacto indisponível mantém o seu último estado.

Quando um contacto fecha, o limite continua durante um minuto para que uma curta ida ou vinda não mova o estore.
Depois da espera, o estore vai para a posição que as regras pretendem. O *Motivo* é *Proteção anti-bloqueio* ou
*Ventilação* enquanto o contacto o sobe ou mantém.

**Exemplos.** `cover.living_room` tem *Posição anti-bloqueio* 100 %, *Posição de ventilação* 30 %, *Posição
máxima* 80 %, e o horário fechou-o (0 %) para a noite. `binary_sensor.terrace_door` é o contacto de aberto,
`binary_sensor.kitchen_window` o de basculante:

| Momento | Resultado |
|---|---|
| 22:00 a porta do terraço abre | o estore vai para 100 % (acima do máximo: a segurança vem primeiro) |
| 22:05 a porta fecha | fica a 100 % durante 60 s e depois vai para 0 % |
| 22:10 a porta está fechada e a janela está basculante (o estore da janela da cozinha funciona da mesma forma) | o estore vai para 30 % e mantém-se aí |
| 22:15 ambas abertas e basculante | 100 %: o aberto ganha |
| numa tempestade com a porta do terraço aberta | 100 %: o limite anti-bloqueio significa totalmente aberto |
| geada, porta aberta | não se move: o estore pode estar congelado |
| *Posição de ventilação* vazia | o estore vai para a fresta, a menor abertura acima de fechado |

## O movimento chegou ao destino? {#did-the-move-arrive}

Após cada posição que a integração envia (automática, ou através das suas próprias entidades), verifica se o
estore chegou lá: com um sensor de potência do motor, quando o motor parou (no mínimo após 10 s, para que também
se note um comando que nunca pôs o motor a trabalhar), sem um, após 1,5 × o tempo de curso + 30 s (180 s quando o
tempo de curso não é conhecido). Pergunta ao módulo pela sua posição e aceita ±2 %. Se o estore não estiver lá,
o mesmo comando é enviado **mais uma vez**. Se também não chegar, o binary sensor *Encravada* liga-se e aparece
um problema de reparação em *Definições → Reparações*; ambos desaparecem no movimento seguinte que chegar ao
destino. Um movimento manual entretanto (interruptor de parede, comando) cancela a verificação. O controlo
automático continua como de costume: estar encravado não bloqueia a decisão seguinte.
**Parar** na entidade cover da própria integração também cancela a verificação: um movimento que parou não volta a ser enviado.

## Tempestade {#storm}

Há tempestade enquanto a velocidade do vento ou as rajadas estão iguais ou acima do seu limite, até 15 minutos
após o último valor acima dele. Durante uma tempestade, um estore com controlo automático está **apenas
totalmente aberto ou totalmente fechado**, nunca a meio (lâminas meio abertas apanham o vento):

- *Extremo mais próximo* (por omissão): o extremo mais próximo do que as outras regras pretendem agora. Um
  estore bloqueado aberto de dia fecha quando a noite começa.
- *Totalmente aberta* ou *Totalmente fechada*: sempre esse extremo.
- Um estore cuja posição máxima está abaixo de 100 % fecha.

Um movimento manual para uma posição intermédia é reposto num extremo em segundos; arrastar no cartão salta
para um extremo.

Uma persiana veneziana ignora a *Posição de tempestade* e a posição máxima: sobe sempre totalmente.

| Situação | Estore de enrolar | Persiana veneziana |
|---|---|---|
| tempestade, *Extremo mais próximo*, máximo 100 % | extremo mais próximo | 100 % |
| tempestade, máximo 80 % | 0 % | 100 % |
| tempestade, *Totalmente fechada* | 0 % | 100 % |

### Calma mais longa no escuro {#longer-calm-in-the-dark}

Um estore ou persiana que volta a descer de noite faz barulho, por isso o fim da tempestade pode ser mais
rigoroso enquanto o sol está abaixo do horizonte. Os limites do escuro nunca iniciam uma tempestade, apenas
impedem que uma em curso termine. Um exemplo com *Tempestade: velocidade do vento a partir de* 22 km/h, *A
tempestade termina após* 10 min, *No escuro: a tempestade termina após* 70 min e *No escuro: calma abaixo de
(vento)* 14 km/h:

| Hora | Vento | Resultado |
|---|---|---|
| 23:00 | 25 km/h | tempestade, totalmente subido |
| 23:10 | 18 km/h | abaixo do limite de tempestade mas sem calma: a espera recomeça |
| 23:30 | 8 km/h | calma, a última agitação foi às 23:10 |
| 00:20 | 8 km/h | 70 minutos depois das 23:10: a tempestade termina, a posição noturna volta a aplicar-se |

De dia, o mesmo vento de 18 km/h não atrasaria nada: a tempestade termina 10 minutos após o último valor de
22 km/h ou mais. O atributo `until` do sensor de tempestade mostra o fim previsto.

## Persianas venezianas: as lâminas {#venetian-blinds-the-slats}

(Experimental.) Cada situação tem a sua própria abertura das lâminas: após a proteção solar, uma manhã escura (o
limiar de luz do dia está à espera), o dia, o crepúsculo e a noite (ver [Persianas venezianas](configuration.md#venetian-blinds)).
Quando a persiana está onde deve e a situação pretende uma abertura diferente da que as lâminas têm, o
controlador define-a: com a posição de inclinação, ou com uma subida curta. Uma tempestade, a geada, um
bloqueio, os contactos de janela e uma pausa manual não dão nenhum passo de lâminas. Após uma subida curta, a
persiana fica uns pontos percentuais acima do seu destino; o controlador memoriza isso e não a envia outra vez
para baixo, o que fecharia as lâminas. Os relatórios durante o movimento não são tomados por operação manual;
um movimento para baixo durante o passo é.

## Geada {#frost}

A ou abaixo do limite de geada os estores não se movem automaticamente: podem estar colados à moldura. A geada
termina 60 minutos após a temperatura ter subido acima do limite. A tempestade continua a atuar durante a geada.

## Inverno {#winter}

O modo de inverno está ativo enquanto a temperatura exterior média ponderada no tempo das últimas 24 horas
estiver abaixo de 12 °C (ou quando o seletor *Modo de inverno* está em *Ligado*). No inverno:

- a −5 °C ou abaixo, um estore fica **fechado todo o dia** como isolamento (uma ação manual substitui-o);
- ao fim da tarde, um estore aberto vai para a posição do crepúsculo e depois fecha como de costume, mas um
  estore que já está fechado **fica fechado**;
- com sol na janela durante o dia, o horário abre-o para aproveitar o calor solar gratuito (a proteção contra o
  calor não atua com frio).

## Ausente e férias {#away-and-holiday}

A casa conta como **ausente** quando a entidade de presença (uma zona, pessoa, device tracker, grupo ou binary
sensor, definida em *Ausente e férias*) disse durante *Ausente após* (15 minutos), sem interrupção, que não está
ninguém em casa, ou quando o interruptor *Férias* está ligado. Chegar a casa conta de imediato. Um estado
`unknown` ou `unavailable` conta como em casa, por isso nada muda quando um sensor falha. Após um reinício sem
ninguém em casa, a casa volta a contar como ausente passado *Ausente após* desde o arranque. Sem uma entidade de
presença, a casa nunca está ausente, a menos que seja férias. O binary sensor *Ausente* mostra-o.

Enquanto ausente:

- A **proteção contra o calor** começa a temperaturas mais baixas: ambos os limites ficam *Ausente: proteção
  contra o calor mais baixa em* (3 °C) mais baixos, para todos os estores, também um com limites próprios. A
  posição de sombra, o sol, a verificação de sol e o limite de previsão de dia quente ficam como estão. Exemplo:
  com os valores por omissão, um estore faz sombra a uma temperatura exterior de 22 °C ou a uma temperatura da
  divisão de 24 °C; enquanto ausente, faz sombra a **19 °C ou 21 °C**.
- A **proteção contra o ofuscamento** não faz nada. Um estore baixado por ofuscamento volta a subir através do
  atraso de abertura habitual.
- Tudo o resto (horário, inverno, tempestade, geada, bloqueios, operação manual, portas e janelas) fica
  inalterado. Com tempo fresco não há sombra adicional: o ganho solar de inverno mantém-se.

Quando alguém chega a casa, os limites habituais voltam a aplicar-se na avaliação seguinte. A proteção contra o
calor termina então através do seu atraso de abertura habitual, para que um estore não salte para cima no
momento em que a porta abre.

### Férias: uma casa com ar de habitada {#holiday-a-lived-in-house}

Em férias, todas as horas do horário deslocam-se um pouco, para que os estores não abram e fechem exatamente ao
mesmo minuto todos os dias. A manhã (fresta e abertura) desloca-se por um número aleatório de minutos, a noite
(crepúsculo e fecho) por outro, cada um entre −*Férias: deslocamento horário até* e +*Férias: deslocamento
horário até* (30 minutos por omissão). A ordem fresta → abertura e crepúsculo → fecho é mantida.

- Os deslocamentos diferem por dia e por estore, mas não por reinício: vêm de um número aleatório feito uma vez
  e guardado, da data e do estore, por isso um reinício ou recarregamento dá as mesmas horas para o mesmo dia.
- O deslocamento vem **depois** dos limites habituais, por isso em férias um estore pode abrir até 30 minutos
  antes do nascer do sol ou fechar até 30 minutos depois da hora de fecho mais tardia.
- As horas de dia útil e de fim de semana seguem o calendário como de costume. O *Dormir até mais tarde* não se altera.

Exemplo: um estore que abre às 07:30 abre às 07:12 num dia de férias (deslocamento da manhã −18) e às 07:51
noutro (+21). A noite desloca-se de forma independente: com um fecho às 20:00 e um deslocamento da noite de +21,
fecha às 20:21. O rasto da decisão do horário mostra os deslocamentos de hoje como `shift_morning` e
`shift_evening` (minutos). Ausente e férias não acrescentam nenhum motivo novo: um estore em proteção contra o
calor continua a mostrar *Sol*.

A integração nunca liga *Férias* por si; use uma automatização (um calendário, uma ausência prolongada) se
quiser isso.
