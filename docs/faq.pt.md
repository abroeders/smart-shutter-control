<!-- source: 56ddeee7bd0c -->
# FAQ e resolução de problemas {#faq-and-troubleshooting}

### Posso receber uma notificação numa tempestade? {#can-i-get-a-notification-in-a-storm}

A integração não envia mensagens por si. Use o sensor de tempestade do controlador base numa automatização
(a sua entidade e a ação de notificação podem ter outros nomes):

```yaml
triggers:
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "off"
    to: "on"
    id: storm
  - trigger: state
    entity_id: binary_sensor.smart_shutter_control_storm
    from: "on"
    to: "off"
    id: calm
actions:
  - action: notify.mobile_app_my_phone
    data:
      message: "{{ 'Storm: shutters and blinds go up' if trigger.id == 'storm' else 'The storm is over' }}"
```

## FAQ {#faq}

**Substitui o controlo próprio dos meus módulos de estores?**
Não. Move as suas entidades cover existentes. Os interruptores de parede e os comandos continuam a funcionar; a
integração nota e faz uma pausa (ver [operação manual](how-it-works.md#manual-operation)).

**Preciso de painéis FV?**
Não. Escolha sensores de luz (lux) como fonte de sol, ou nenhuma: nesse caso a integração usa a entidade de
meteorologia e, não havendo, apenas a geometria (a proteção contra o calor atua então sempre que o sol está na
janela e está calor).

**Que sensor de luz serve?**
Um que meça sol direto: 50 000–100 000 lx. Muitos sensores de movimento ficam-se por alguns milhares de lux; a
página de fontes mostra o valor mais alto de cada sensor nos últimos 30 dias e avisa quando provavelmente satura.

**Tenho de calibrar?**
Não, mas sem calibração 50 % significa metade do tempo de curso, o que costuma ficar bem abaixo do meio, e a
fresta usa uma posição fixa do módulo (20 %).

**Um estore pode ter horas diferentes?**
Sim: *Reconfigurar → Substituições do horário*. Tudo o que deixar em *Herdar* segue o horário base.

**Como impeço a integração de mover um estore?**
Desligue o seu interruptor *Controlo automático*.

**Posso usá-la em automatizações?**
Sim. Use a entidade cover do estore da integração (os seus movimentos contam como manuais), os interruptores
*Controlo automático* e *Dormir até mais tarde*, e o botão *Retomar o controlo automático*.

**Como fecho todos os estores por um aviso de granizo, ou os deixo em paz enquanto lavo as janelas?**
Bloqueie-os a partir de uma automatização com a ação `smart_shutter_control.set_lock`: *Forçar fecho* durante
algum tempo, *Forçar abertura*, ou *Manter* para os deixar onde estão. A tempestade e a geada continuam a ter
prioridade, e uma porta aberta continua a subir um estore fechado. Ver [Ações](actions.md).

**Como descubro a orientação da minha janela?**
Segure uma aplicação de bússola na horizontal contra o vidro, com a borda superior a apontar para fora da janela:
a leitura é a orientação. Sul é 180°, oeste 270°. Uma janela virada 20° a oeste do sul é 200°. Com um valor
errado, o sol está na janela à hora errada do dia: verifique o binary sensor *Sol na janela* ao meio-dia (sul)
ou ao fim da tarde (oeste). Mais em [Configuração](configuration.md#window-direction-tilt-and-sun-elevations).

**Qual é a diferença entre *Posição máxima* e *Posição aberta*?**
A *Posição aberta* é o que o horário pede na fase de dia. A *Posição máxima* limita todos os destinos
automáticos (não o fecho). Com uma *Posição aberta* de 100 % e uma *Posição máxima* de 80 %, o estore abre até
80 %; com uma *Posição aberta* de 60 % e um máximo de 80 %, até 60 %. Ver [Posição máxima](configuration.md#maximum-position).

**Duas regras discordam. Qual ganha?**
A que tem o número de prioridade mais baixo, exceto que a proteção contra o calor e contra o ofuscamento só
baixam e ganha a mais baixa. A tempestade, a geada, o bloqueio, os limites de temperatura e a pausa manual vêm
primeiro. Ver [Que regra ganha](how-it-works.md#which-rule-wins-examples).

**Alterei um valor nas Definições do estore, mas nada muda.**
A posição máxima, as posições de proteção contra o calor e contra o ofuscamento, *Ofuscamento a partir de* e os interruptores *Proteção contra o calor* e *Proteção contra o ofuscamento* também são entidades.
Depois de alterar a entidade, o seu valor é mantido. Altere-o na entidade (ver
[Entidades](entities.md#each-shutter)).

**Dormir até mais tarde: o que faz?**
O interruptor *Dormir até mais tarde* mantém o estore fechado nas próximas fases de fresta e de dia, até *Dormir
até mais tarde até* (digamos 09:00) ou até uma ação manual. Se for ligado depois das 09:00, vale para a manhã de amanhã.

**Porque é que o estore não abre totalmente?**
Verifique a *Posição máxima* e a *Posição aberta* do horário. O controlo automático nunca passa da posição
máxima; à mão é possível.

<a id="why-does-the-shutter-never-show-closed"></a>
**Porque é que o estore nunca mostra *fechado*?**
Com uma *Posição mínima* (ou uma *Posição noturna* acima de 0 %, ou *Fresta noturna*), o estore pára antes de
0 %, e o Home Assistant só mostra uma cover como *fechada* a 0 %. Uma automatização que espera por *fechado* nunca
dispara; use antes a posição, por exemplo *a posição atual é no máximo 25*.

**Porque é que o estore primeiro desce até ao fim e depois sobe um pouco?**
É o *fechado primeiro*: quando a fase da noite envia um estore para uma posição acima de 0 %, primeiro fecha
totalmente para que o módulo corrija a sua estimativa de posição, e só depois vai para a posição. Após
*Percurso de referência após* movimentos sem um extremo, o mesmo acontece em qualquer movimento. Defina
*Percurso de referência após* como 0 para desligar a contagem (a noite continua a fechar primeiro). Ver
[Estores que nunca chegam a um extremo](calibration.md#shutters-that-never-reach-an-end).

**Os meus estores desceram por ofuscamento numa manhã cinzenta. Porquê?**
Nas primeiras semanas a integração ainda não aprendeu a potência FV com céu limpo para cada posição do sol
(o atributo `learned_days` do fator solar abaixo de `learned_days_needed`) e usa uma curva aproximada a partir
da potência de pico FV. Defina a *Inclinação dos painéis* e a *Orientação dos painéis* (reconfigure o controlador
base) para que essa curva se ajuste; enquanto é recente, uma entidade de meteorologia que indique céu nublado
também impede sol forte. Sem uma entidade de meteorologia, adicione uma, ou aumente *Ofuscamento a partir de*
nas primeiras semanas.

**Parei ou invertei o estore enquanto se movia, e ele voltou atrás. Porquê?**
Desde #108, uma inversão durante um movimento automático é reconhecida como manual. Parar a meio só é reconhecido
com um sensor de potência do motor; sem um, a integração não distingue uma paragem de um módulo lento e envia a
sua posição mais uma vez. Prima o interruptor outra vez, ou use depois o botão *Retomar o controlo automático*.

**Porque é que o meu estore abriu 20 minutos mais cedo?**
Provavelmente o modo de férias: com o interruptor *Férias* ligado (ver o binary sensor *Ausente* e o rasto da
decisão do horário, `shift_morning` e `shift_evening`) todas as horas do horário deslocam-se até *Férias:
deslocamento horário até* minutos (30 por omissão), diferente em cada dia, para que a casa pareça habitada.
Desligue *Férias*, ou defina o deslocamento como 0, para ter horas exatas. Ver [Ausente e férias](how-it-works.md#away-and-holiday).

**A integração aprende? Quanto tempo demora?**
Sim. Aprende o valor com céu limpo da sua potência FV ou dos seus sensores de luz por posição do sol: cerca de
uma semana para as posições por onde o sol passa todos os dias agora, e as posições de outra estação nessa
estação. Até lá, estima. Ver [Aprendizagem](how-it-works.md#learning-the-first-weeks).

**Que potência de pico FV indico: a dos painéis ou a do inversor?**
A dos painéis: a soma das suas potências em Wp (20 × 400 Wp = 8 kWp), também quando o inversor tem uma potência
inferior, e para todos os sistemas cujos sensores FV adicionou. Um valor demasiado baixo faz o fator solar
atingir 100 % com demasiada facilidade nas primeiras semanas. Altere-a em *Reconfigurar* do controlador base.

**Está sol e o sol está na janela, mas o estore não desce. Porquê?**
A proteção contra o calor também precisa de calor: uma temperatura exterior a partir de 22 °C ou uma temperatura
da divisão a partir de 24 °C (ou uma previsão de dia quente; enquanto não está ninguém em casa, ambos os limites
ficam 3 °C mais baixos). Num dia de sol mas fresco, deixa o estore aberto de propósito. Para o sol baixo e
ofuscante do outono e do inverno, ligue a *Proteção contra o ofuscamento*. A lista de decisão (*Porquê?* no
cartão) mostra `too_cold` com os valores.

**Os feriados do meu calendário incluem dias como o Dia da Mãe.**
Um calendário de uma agenda online costuma listar datas comemorativas além dos feriados oficiais. *Configurar →
Feriados*, segundo passo: desmarque os dias que são dias úteis para si.

**O meu sensor de luz parece parar em alguns milhares de lux.**
Muitos detetores de movimento só medem luz até alguns milhares de lux: ficam cheios com qualquer luz do dia.
Quando escolhe sensores de luz, o formulário mostra o valor mais alto de cada sensor nos últimos 30 dias e avisa
quando um fica abaixo de 10 000 lx. Use um sensor exterior que chegue a 50 000 lx ou mais, ou escolha a potência FV.

**Que sensor de vento devo usar?**
Um anemómetro abrigado lê valores baixos. A página de tempestade mostra os valores mais altos dos últimos 30
dias; defina os limites a partir deles. Um valor de rajadas de um serviço meteorológico é muitas vezes mais
representativo.

**Os estores abrem ou fecham mais tarde do que o horário indica. Porquê?**
Com o [limiar de luz do dia](configuration.md#daylight-gate) ligado, uma mudança espera pelo nível de luz. O
sensor *Próxima ação* mostra `light_gate`: `waiting` significa que o nível ainda não foi atingido. Move-se
mesmo assim em *Abrir não depois de* ou *Fechar não depois de*.

**Posso usar o limiar sem um sensor de luz?**
Não. As páginas de luz do dia só oferecem as suas definições com um sensor de luz, seja o base ou um do estore.
Sem um, o horário funciona pelo relógio e pelo sol.

### A persiana sobe um pouco após a proteção solar {#the-blind-goes-up-a-little-after-sun-protection}

É a *Subida curta* que abre as lâminas de uma persiana veneziana. Desligue *Lâminas* se quiser que fiquem
fechadas, defina a duração dessa situação como 0, ou escolha uma mais curta. Ver
[Persianas venezianas](configuration.md#venetian-blinds).

### As lâminas não abrem numa manhã escura {#the-slats-do-not-open-on-a-dark-morning}

*Manhã escura* precisa do limiar de luz do dia com um sensor de luz, de um valor acima de 0 e de a persiana
estar na posição da noite. Após uma ação manual, o controlo automático faz primeiro uma pausa. Uma subida curta
não dá nenhum passo depois de a persiana ter subido.

## Resolução de problemas {#troubleshooting}

| Problema | Verificar |
|---|---|
| O estore não se move | sensor *Motivo*: desligado (interruptor *Controlo automático*), manual (botão *Retomar*), geada, ou o estore já está no destino |
| Volta atrás depois de eu o mover | *Após uma ação manual* é *Ignorar*, ou há uma tempestade ativa, ou aplica-se um limite de temperatura (*Fechar acima de* / *Fechar abaixo de*): estes vêm antes da pausa manual |
| Sobe e desce com as nuvens | aumente *Abrir após*, ou diminua *Sol a partir de* |
| O sol baixo de inverno entra na divisão | ligue a *Proteção contra o ofuscamento* nesse estore; defina *Posição contra o ofuscamento* e *Ofuscamento a partir de* |
| A proteção contra o calor nunca atua | binary sensor *Sol na janela* (orientação da janela, elevações); sensor *Fator solar*; os limites de calor |
| Faltam feriados | *Configurar → Feriados*: escolha o calendário e o segundo passo lista os seus dias. Um calendário que carrega tarde é lido outra vez quando fica disponível |
| A calibração pára cedo ou espera muito | defina ou verifique o *Sensor de potência do motor* (tem de ler cerca de 0 W em repouso), ou meça o *Tempo de curso* |
| O estore fica *a abrir* ou *a fechar* | o *Sensor de potência do motor* ficou preso acima de 5 W (perdeu-se o relatório de 0 W). Pára de contar quando não comunica há tempo de curso × 1,5 + 30 s (180 s sem tempo de curso), no máximo um minuto depois. Exemplo: tempo de curso de 40 s, ou seja, 90 s após o último relatório |
| O cartão não está no seletor de cartões | recarregue o navegador (após uma atualização, o cartão antigo pode estar em cache) |
| O formulário de definições recusa um valor | a mensagem diz qual: uma orientação tem de estar entre 0–360°, a elevação mais baixa do sol abaixo da mais alta, uma posição de calibração entre 1–99 sem repetições, uma linha de feriado como `2026-12-24 name` ou `12-31 name` |
| Nomes de entidades no idioma errado | *Configurar → Idioma*; os nomes que alterou você mesmo mantêm-se |

**Registos:** adicione ao `configuration.yaml` e reinicie:

```yaml
logger:
  logs:
    custom_components.smart_shutter_control: debug
```

**Diagnósticos:** *Definições → Dispositivos e serviços → Smart Shutter Control → ⋮ → Transferir diagnósticos* dá
um ficheiro JSON para o controlador base e cada estore: as definições, os valores do sol e do tempo e, por
estore, a sua posição, fase, motivo, a decisão de cada regra, a próxima ação e o último comando. As coordenadas,
o nome da localização e as entidades de pessoas e device trackers são substituídos por `**REDACTED**`. Os nomes
dos estores e os outros ids de entidades ficam no ficheiro, por isso abra-o e verifique-o antes de o anexar a um
pedido. O sensor *Calibração* (atributos) e o histórico de *Motivo* também mostram o que a integração decidiu e porquê.
