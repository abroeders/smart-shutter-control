<!-- source: 6161fc708e6a -->
# Cartão do Lovelace {#lovelace-card}

A integração inclui um cartão e adiciona-o a todos os painéis: não é preciso adicionar nenhum recurso. Escolha
**Smart Shutter** no seletor de cartões, ou adicione-o em YAML.

![Um estore](images/card-light.png)

## Um estore {#one-shutter}

```yaml
type: custom:smart-shutter-card
device_id: <the shutter's device>
```

Para usar o cartão em YAML, copie o *dispositivo* do estore a partir do endereço da página do dispositivo ou escolha-o no editor do cartão.

- **Desenho:** o estore na sua posição real (calibrada). Arraste a pega azul da barra inferior para cima ou
  para baixo: uma barra de sombra mostra o destino, e ao soltar o estore move-se para lá. Só a pega move o
  estore, por isso deslizar sobre o desenho num telemóvel não faz nada. Isto conta como uma ação manual, por
  isso o controlo automático faz uma pausa (ver *Operação manual*). Durante uma tempestade, o destino salta
  para totalmente aberto ou totalmente fechado.
- **Teclado:** foque o desenho; ↑/↓ 5 %, Page Up/Down 25 %, Home abre, End fecha, Enter para mover,
  Escape para cancelar.
- **Lâminas:** vê-se luz entre as lâminas sempre que o estore não está totalmente fechado, também na posição
  de fresta (barra no peitoril, intervalos abertos); só totalmente fechado é que ficam encostadas.

    ![A posição de fresta](images/card-slit.png)

- **A vista através da janela:** uma paisagem de desenho animado atrás do estore com a luz real (noite com
  estrelas, crepúsculo, dia), o tempo (nuvens, chuva, neve, nevoeiro, relâmpagos), o sol e a lua (com a sua
  fase) no seu lugar tal como se veem por esta janela, as folhas da estação e árvores que baloiçam com o vento
  (com mais força numa tempestade). Totalmente fechado não se vê nada; caso contrário, a vista aparece pelas
  frestas e por baixo da barra inferior. Com movimento reduzido, tudo fica parado.
    - **Por janela:** cada orientação de janela tem a sua própria paisagem, o céu é mais claro e mais quente
      do lado do sol, e um arco a tracejado mostra o percurso do sol hoje, de este a oeste, até onde esta
      janela o vê (uma janela a norte não vê nenhum no inverno).
    - **Nuvens que condizem com a luz:** a quantidade de nuvens segue a nebulosidade. De dia, a luz medida
      (potência FV ou sensores de luz, ou o sensor de luz da fachada da própria janela) conta três vezes mais do
      que a entidade de meteorologia, que indica o valor de uma área vasta. Um sol à vista que não está forte
      tem uma nuvem cinzenta à frente; quando o sol rompe durante algum tempo, a nuvem desliza para o lado.

| Dia de verão | Tempestade de outono | Lua cheia | Neve |
|---|---|---|---|
| ![Verão](images/card-view-summer.png) | ![Tempestade](images/card-view-storm.png) | ![Noite](images/card-view-night.png) | ![Neve](images/card-view-snow.png) |

- **Posição máxima:** uma marca laranja à esquerda da janela quando está abaixo de 100 %.
- **Posição mínima:** uma marca laranja à esquerda da janela quando está acima de 0 %.

    ![A posição mínima](images/card-minimum.png)

- **Botões:** abrir, parar, fechar.
- **Estado:** a posição, porque é que o estore está onde está (sol, horário, dormir mais, manual até …,
  tempestade, geada, inverno, porta aberta, janela basculante) e as duas ações seguintes do horário. **Porquê?**
  desdobra o que cada regra disse, com a que decidiu a negrito: *Proteção contra o ofuscamento: no máximo 40 %
  (fator solar 100 % ≥ 55 %)*, *Proteção contra o calor: sem calor (9,5 °C < 22 °C)*
  (temperaturas no seu sistema de unidades, p. ex. *49,1 °F < 71,6 °F*), *Contactos de janela e porta: no mínimo 100 % (aberto)*.
- **Interruptores:** *Automático* e *Dormir mais*; *Retomar* durante uma pausa manual; *O sol saiu da janela*
  enquanto o sol baixou o estore, pela proteção contra o calor ou o ofuscamento (regista um ponto do horizonte da janela).

Abaixo de 360 px de largura, o estado passa para baixo do desenho.

![Arrastar](images/card-drag.png) ![Estreito, em neerlandês](images/card-narrow.png)

## Persianas venezianas {#venetian-blinds}

Uma persiana veneziana (experimental) é desenhada com lâminas separadas, abertas ou fechadas: a partir da
posição de inclinação quando a cover a tem, caso contrário abertas após o pequeno movimento que as abre. O
cartão mostra as lâminas; não as controla.

| Lâminas abertas | Lâminas fechadas |
|---|---|
| ![Lâminas abertas](images/card-blind-open.png) | ![Lâminas fechadas](images/card-blind-closed.png) |

## Todos os estores {#all-shutters}

Escolha o **controlador base** como dispositivo: um mosaico por estore com um pequeno desenho, a sua posição e
o motivo, e abrir/parar/fechar. Tocar num mosaico abre a janela de diálogo do estore. *Dormir mais (todos)* e
os avisos de tempestade e geada ficam no topo.

```yaml
type: custom:smart-shutter-card
device_id: <the base controller's device>
```

![Todos os estores](images/card-overview.png)

## Idioma {#language}

| Opção | Significado |
|---|---|
| cartão `language: en`, `nl`, `de`, `fr`, `es`, `pt`, `it`, `zh-Hans`, `ko`, `ja` ou `th` | este cartão nesse idioma |
| nenhuma | o *Configurar → Idioma* da integração; com *Idioma do sistema*, o idioma do seu perfil |

```yaml
type: custom:smart-shutter-card
device_id: <the shutter's device>
language: nl
```

Uma variante regional usa o conjunto mais próximo (`pt-BR` → português, `zh-Hant` → chinês simplificado,
`de-CH` → alemão); qualquer outro idioma mostra inglês.

A definição de idioma da integração também dá nome às suas entidades. Os ecrãs de definições e os valores de
estado nos cartões do próprio Home Assistant seguem sempre o idioma do seu perfil.

## Tema escuro {#dark-theme}

![Escuro](images/card-dark.png)
