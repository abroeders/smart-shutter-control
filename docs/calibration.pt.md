<!-- source: 45b718bea4ad -->
# Calibração {#calibration}

## Porquê {#why}

A maioria dos módulos de estores só conhece o tempo de curso entre os extremos. A «50 %» já correram metade
desse tempo, mas o estore fica então **abaixo** do meio, por três razões:

1. **O rolo engrossa.** Cada volta enrola mais comprimento de lâmina à medida que o rolo fica mais grosso, por
   isso o estore move-se devagar no início e mais depressa depois.
2. **Frestas entre as lâminas.** A partir de fechado, a primeira parte do curso limita-se a afastar as lâminas
   (luz pelas frestas) antes de a barra inferior sair do peitoril.
3. **Direção.** Se o motor for mais lento a subir do que a descer, a mesma posição do módulo corresponde a uma
   altura diferente em cada direção.

Depois da calibração, a cover e o cartão da integração mostram a posição **real** (a altura da abertura por
baixo da barra inferior, como proporção da janela), e um destino de 50 % acaba a meio caminho, venha de onde
vier. Totalmente aberto e totalmente fechado usam sempre os extremos do próprio módulo (os seus fins de curso):
a integração envia o abrir ou fechar do módulo (as setas), não a posição 100 ou 0, para que o módulo funcione
até parar no seu limite mesmo que a sua própria estimativa do tempo de curso tenha derivado.

## Duas formas {#two-ways}

*Reconfigurar → Calibrar* no estore oferece:

- **Assistente:** move o estore e pede medições (abaixo).
- **Editar tabela:** edite você mesmo os pontos medidos (ver [Editar a tabela](#edit-the-table)).

![Menu Calibrar com Assistente e Editar tabela](images/ha-cal-menu.png)

## O assistente {#the-assistant}

Numa [persiana veneziana](configuration.md#venetian-blinds) o assistente salta o passo 3: não há ponto de
elevação nem fresta, e a tabela não tem campos de fresta.

*Reconfigurar → Calibrar → Assistente* no estore. Tenha uma fita métrica à mão. O controlo automático desse
estore faz uma pausa enquanto o assistente corre. Não corre durante uma tempestade.

![O assistente a começar, a pedir a altura da janela](images/ha-cal-start.png)

1. **Altura da janela** em cm, ou em polegadas com as unidades habituais dos EUA (ou deixe vazio e indique as
   aberturas em % da janela). As aberturas são então medidas na mesma unidade, em polegadas até um quarto de polegada.
2. O estore **fecha**.
3. **Ponto de elevação:** o estore sobe em passos de 2 % e pergunta *A barra inferior saiu do peitoril?* até
   responder que sim. O passo anterior é a **fresta**: todas as frestas abertas, a barra ainda no peitoril.

    ![Confirmar que a barra inferior levantou](images/ha-cal-lift.png)

4. **Quatro pontos a subir**, distribuídos pelo curso acima do ponto de elevação. Em cada ponto: meça a
   abertura por baixo da barra inferior.

    ![Medir uma abertura num ponto de calibração](images/ha-cal-measure.png)

5. O estore **abre totalmente** e depois os mesmos pontos **a descer**.
6. **Resultado:** a posição do módulo para 50 % em cada direção, e o quão bem o modelo se ajusta. Uma diferença
   de mais de cerca de 5 % entre as direções significa que o motor é mais rápido num sentido.

Com um **sensor de potência do motor**, o assistente vê quando o motor pára; sem um, mede primeiro o **tempo de
curso** (abre totalmente e depois fecha totalmente) e espera o tempo previsto em cada movimento. Enquanto espera,
pergunta também ao módulo pela sua posição de 5 em 5 segundos, de modo que um módulo que não comunica por si
próprio também é visto a chegar, e o assistente continua assim que a posição chega.

### Exemplo prático {#worked-example}

A janela de `cover.living_room` tem 150 cm de altura. O assistente fecha o estore e levanta-o em passos de 2 %.
Aos 34 % a barra inferior saiu do peitoril, por isso o ponto de elevação é 34 % e a **fresta** é o passo
anterior: 32 %. Os quatro pontos a subir distribuem-se pelo curso acima do ponto de elevação (66 %), a 15, 40,
65 e 90 % dele: posições do módulo 44, 60, 77 e 93. Em cada um mede a abertura por baixo da barra, por exemplo
18 cm a 44 %, que introduz como 18 (cm), cerca de 12 % da janela. A descer, as mesmas posições são medidas outra
vez. O resultado poderá dizer: *50 % é atingido na posição do módulo 66 a subir e 71 a descer*. Um destino de
50 % envia então 66 quando o estore vem de baixo e 71 quando vem de cima.

**Ler o resultado.** Uma diferença de cerca de 2 % ou menos entre as direções: igualmente rápido. Mais de 5 %:
o motor é mais lento num sentido, e o modelo trata disso; verifique o ajuste mostrado por direção. O ajuste é
bom quando fica dentro de 3 % da janela.

**Adicionar um ponto de calibração** move o estore desde fechado (↑) ou desde aberto (↓) para uma posição do
módulo à sua escolha, e pede a abertura. Use-o para melhorar uma curva sem medir tudo outra vez.

## Editar a tabela {#edit-the-table}

*Reconfigurar → Calibrar → Editar tabela* mostra os pontos guardados como uma lista de linhas, prontas para
alterar, alargar ou remover. Use-a para corrigir um valor, para introduzir medições feitas antes ou para dar a
mesma calibração a uma janela idêntica.

![Pontos de calibração na tabela](images/ha-cal-table.png)

| Posição do módulo (%) | A subir: abertura (%) | A descer: abertura (%) |
|---|---|---|
| 34 | 9 | 1 |
| 53 | 30 | 22 |
| 73 | 60 | 53 |
| 92 | 90 | 86 |

- **Posição do módulo:** a posição que o módulo comunica (segue o tempo de curso).
- **A subir / a descer:** a abertura por baixo da barra inferior em % da janela, medida quando o estore veio de
  baixo (a subir) ou de cima (a descer). Uma célula pode ficar vazia.
- **Fresta a subir / a descer:** a posição do módulo com as frestas das lâminas abertas e a barra inferior
  ainda no peitoril (opcional).

Os valores são verificados em *Submeter*:

| Mensagem | Significado |
|---|---|
| posição do módulo fora do intervalo / duas vezes | uma posição do módulo tem de estar entre 1 e 99 e aparecer uma só vez |
| abertura fora do intervalo | uma abertura tem de estar entre 0 e 100 (%) |
| pontos a menos | pelo menos uma direção precisa de dois pontos |
| a abertura diminui | numa direção a abertura não pode diminuir quando a posição do módulo aumenta |

Pelo menos uma direção precisa de dois pontos; uma direção com menos usa a outra. Por direção, a abertura não
pode diminuir enquanto a posição do módulo aumenta. Depois de *Submeter* vê o resultado (a posição do módulo
para 50 % e o ajuste por direção); *Submeter* outra vez guarda-o.

## Estores que nunca chegam a um extremo {#shutters-that-never-reach-an-end}

O módulo só corrige a sua estimativa de posição num fim de curso, e a calibração associa posições reais a
posições do módulo: um erro na estimativa move o estore na mesma medida. Um estore que visita um extremo todos
os dias (fechado à noite, aberto de dia) mantém-se em sintonia. Uma *Posição mínima* e uma *Posição máxima*
juntas podem eliminar as duas visitas, por exemplo 25 % e 80 %. A rapidez com que um módulo deriva depende do
módulo; não é medida aqui.

Por isso a integração conta os movimentos sem extremo por estore (*Movimentos desde um extremo* nos atributos do sensor
*Motivo*). Após *Percurso de referência após* movimentos (4 por omissão, 0 = nunca), o movimento seguinte vai
primeiro a um extremo e só depois à sua posição:

| Definições | O que acontece |
|---|---|
| mínimo 0 %, máximo 100 % | nada: a noite fecha totalmente todos os dias, a contagem recomeça diariamente |
| mínimo 25 %, máximo 100 % | noite: fechado primeiro, manhã: totalmente aberto; ambos os extremos todos os dias. Num dia com muitos movimentos de proteção contra o calor, o quinto movimento passa primeiro pelo extremo mais próximo |
| mínimo 25 %, máximo 80 % | todas as noites 80 → 0 → 25 % (fechado primeiro), por isso a contagem recomeça diariamente; o extremo aberto nunca é usado |
| mínimo 25 %, máximo 80 %, contacto da porta aberto | o extremo fechado não é permitido e o extremo aberto está excluído: sem desvio até a porta ser fechada |

Uma cover sem suporte de abrir e fechar recebe o mesmo desvio com `set_cover_position` 0 ou 100; isso não
consegue provar que o fim de curso foi atingido. Uma cover que já indica o extremo que devia visitar não é
enviada para lá outra vez.

## O modelo {#the-model}

Por direção, a abertura real `o` resulta da posição do módulo `m` como uma quadrática limitada,
`o = a·m + b·m² − c`, ajustada aos seus pontos (o rolo engrossa linearmente a cada volta; `c` é a zona das
frestas). Quando isso não se ajusta dentro de 3 % da janela, é usada em vez disso uma curva monótona suave
pelos pontos. O sensor *Calibração* mostra o modelo e o ajuste por direção.

Para enviar uma posição real, a integração inverte a curva da direção em que o estore se vai mover, e escolhe a
posição inteira do módulo mais próxima. Memoriza esse comando: enquanto o módulo se mantiver nela (com uma
margem de 1), o estore mostra a posição real que foi enviada, também após um reinício. Quando o estore é movido
para outro lado, a posição real segue a curva da direção desse movimento; um movimento de menos de 3 pontos do
módulo não muda a direção.
