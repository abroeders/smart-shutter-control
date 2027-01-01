<!-- source: 6a158f7affca -->
# Entidades {#entities}

Os nomes seguem a definição *Idioma* da integração (ou o idioma do sistema do Home Assistant).

## Controlador base {#base-controller}

![A página de dispositivo e as entidades do controlador base](images/ha-device-base.png)

| Entidade | Mostra ou faz |
|---|---|
| sensor *Fator solar* | potência FV ou iluminância em % do seu valor aprendido com céu limpo para esta posição do sol; atributos `source` (`learned`, `pv_peak`, `pv_peak_weather`, `lux_learned`, `lux_limit`, `weather`, `geometry`), `sun_source`, `weather`, `cloud_coverage` (%, da entidade de meteorologia, para o cartão), `lux`, `sun_azimuth`, `sun_elevation`, `learned_days` (dias com dados para a posição atual do sol) e `learned_days_needed` (7: a partir daí `source` é `learned`) |
| sensor *Máximo previsto* | temperatura máxima de hoje, da previsão diária da entidade de meteorologia; atributo `date` |
| binary_sensor *Sol* | fator solar acima do limite (com histerese) |
| binary_sensor *Dia quente* | o máximo previsto para hoje atinge o limite base de dia quente; atributos `forecast_max`, `limit` |
| binary_sensor *Fim de semana ou feriado* | hoje usa as horas de fim de semana; atributo `holiday` (o seu nome) |
| binary_sensor *Tempestade* | tempestade (ver [Como funciona](how-it-works.md#storm)); atributos `source` (vento ou rajada), `value`, `since`, `until`, `wind`, `gust` (km/h) |
| binary_sensor *Geada* | geada: sem movimentos automáticos; atributo `since` |
| binary_sensor *Inverno* | modo de inverno ativo; atributos `mean_24h`, `mode` |
| binary_sensor *Ausente* | ligado enquanto a casa conta como ausente: ninguém em casa durante o tempo de *Ausente após*, ou férias; atributo `since` (desde quando está ausente; vazio quando há alguém em casa). Sem classe de dispositivo, pois *Presença* significaria o contrário |
| switch *Férias* | ligado: modo de férias. A casa conta de imediato como ausente e as horas do horário deslocam-se aleatoriamente todos os dias. Só você ou uma automatização o liga; a integração nunca o faz. Mantém-se após reinícios |
| select *Modo de inverno* | *Auto* (pela média de 24 horas), *Ligado*, *Desligado* |
| switch *Dormir até mais tarde (todos os estores)* | liga ou desliga o dormir até mais tarde em todos os estores |
| switch *Controlo automático (todos os estores)* | desligado: nenhum estore se move por si, **nem sequer numa tempestade**; a operação manual continua a funcionar. De novo ligado: todos os estores vão de imediato para a posição pretendida. Os interruptores *Controlo automático* de cada estore mantêm o seu estado |

## Cada estore {#each-shutter}

![A página de dispositivo e as entidades de um estore](images/ha-device.png)

| Entidade | Mostra ou faz |
|---|---|
| cover *Estore* (uma persiana veneziana: *Persiana*) | a posição real (calibrada); abrir, fechar, parar e definir posição funcionam como uma ação manual. *A abrir*/*a fechar* enquanto se move. Atributos `module_position`, `direction`, `calibrated`, `slit`, `physical_cover` (o id de entidade da cover que move). Uma persiana veneziana tem a classe de dispositivo *blind* e mostra a posição de inclinação quando a sua cover indica uma |
| number *Abertura* | a abertura real em %; ao defini-la, o estore move-se para lá (manual, ignora a posição máxima) |
| number *Posição máxima* | o controlo automático nunca abre mais o estore |
| number *Posição mínima* | o controlo automático nunca fecha mais o estore |
| number *Posição de proteção contra o calor* | posição durante a proteção contra o calor |
| number *Posição contra o ofuscamento* | posição durante a proteção contra o ofuscamento |
| number *Ofuscamento a partir de* | fator solar (%) a partir do qual o sol conta como forte para a proteção contra o ofuscamento |
| switch *Controlo automático* | desligado: a integração não move este estore; ligado: move-o de imediato para a posição pretendida |
| switch *Proteção contra o calor* | proteção contra o calor para este estore |
| switch *Proteção contra o ofuscamento* | proteção contra o ofuscamento para este estore (desligada por omissão) |
| switch *Dormir até mais tarde* | fica fechado nas próximas fases de fresta e de dia; termina com uma ação manual ou em *Dormir até mais tarde até*. Se for ligado depois dessa hora ter passado hoje, vale para amanhã. Sobrevive a um reinício |
| binary_sensor *Encravada* (diagnóstico) | ligado quando um movimento não chegou ao destino, nem sequer após uma segunda tentativa; atributos `target`, `position` (posições do módulo). Um problema de reparação diz o mesmo; ambos desaparecem no movimento seguinte que chegar ao destino (ver [Como funciona](how-it-works.md#did-the-move-arrive)) |
| select *Bloqueio* | *Nenhum*, *Manter*, *Forçar abertura* ou *Forçar fecho*: mostra o bloqueio do estore e define um sem hora de fim; atributo `until` (a hora de fim de um bloqueio definido com duração, caso contrário vazio). Ver [Bloqueios](how-it-works.md#locks) e a [ação](actions.md) |
| button *Retomar o controlo automático* | termina uma pausa manual e um bloqueio, e move o estore para a posição pretendida |
| button *O sol deixou a janela* | regista o ponto onde o sol sai agora da janela como um ponto do seu [horizonte](how-it-works.md#sun-on-the-window) |
| sensor *Motivo* | porque é que o estore está onde está: inativa, controlo automático desligado, controlo automático em pausa (todos os estores), manual, a calibrar, sol, horário, dormir até mais tarde, tempestade, geada, limite de calor, limite de frio, inverno, ofuscamento, bloqueado, proteção anti-bloqueio, ventilação. Atributos `target_position`, `max_position`, `min_position`, `moves_since_end`, `reference_run` (está a decorrer um percurso de referência), `slat_step` (persiana veneziana: `pending`, `done` ou `none`), `language`, `decision` (o que cada regra disse, ver [Como funciona](how-it-works.md#rules-and-priorities)) |
| sensor *Próxima ação* | hora da próxima mudança de fase; atributos `phase`, `position`, `following` (as duas seguintes), `overrides`, e com um sensor de luz `light_gate` (`off`, `waiting`, `passed`, `fallback`), `light_level` e `light_released` (o [limiar de luz do dia](configuration.md#daylight-gate)) |
| sensor *Fase* | noite, fresta, dia ou crepúsculo |
| sensor *Estado* | fechado, fresta (frestas abertas, barra no peitoril), parcialmente aberto, aberto; atributos `opening`, `module_position` |
| sensor *Calibração* (diagnóstico) | calibrada ou não; os pontos, o modelo e o ajuste por direção |
| binary_sensor *Sol na janela* | o sol está em frente à janela e não está bloqueado (apenas geometria); atributos `phase` e `glare_phase` (o estado da proteção contra o calor e o ofuscamento: `open`, `pending`, `shading` ou `leaving`), `window_azimuth`, `window_tilt`, `incidence`, `shading_from_depth` (com os campos da divisão), `horizon` (a elevação mais baixa na direção atual do sol, com um horizonte); com um sensor de luz da fachada também `sunny`, `sun_factor`, `lux`, `source` |
| binary_sensor *Pausa manual* | o controlo automático está em pausa após uma ação manual; atributos `since`, `until`, `source` |

O rasto da decisão inclui uma linha *contacts* enquanto um contacto de aberto ou de basculante aplica um
limite de proteção anti-bloqueio ou de ventilação, e enquanto o mantém durante um minuto após o fecho.

**Definições e entidades.** *Posição máxima*, *Posição mínima*, *Posição de proteção contra o calor*, *Posição contra o ofuscamento*, *Ofuscamento a partir de* e os
interruptores *Proteção contra o calor* e *Proteção contra o ofuscamento* começam com o valor das *Definições*
do estore (*Controlo automático* começa ligado). Depois de alterar a entidade, o seu valor é mantido; alterar
depois o campo nas *Definições* não o substitui. Exemplo: a *Posição máxima* é 100 % nas *Definições*; define o
number para 80 %; uma alteração posterior nas *Definições* para 90 % deixa o number em 80 %. Defina-o na entidade.
