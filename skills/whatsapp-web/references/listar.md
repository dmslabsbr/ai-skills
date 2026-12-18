# Listar conversas

## Escopo e leitura

- Para “todas”, use **Tudo** sem busca ou filtro residual e depois **Arquivadas** separadamente. Na ausência de arquivadas, registre a lista vazia se a interface o confirmar. Para um subconjunto, respeite o filtro solicitado. Guarde a superfície inicial para restaurá-la quando possível. Não abra chats nem altere o estado de leitura.
- Extraia uma linha por conversa com `[nome, nãoLidas, etiqueta, lista]`. Use `Principal` ou `Arquivadas`. Preserve Unicode, emojis, nomes repetidos e números como texto. Não inclua horário, remetente, prévia, ícones de menção ou nome da comunidade como etiqueta.
- Confira na aba atual a estrutura do painel. No WhatsApp Business em português, a grade **Lista de conversas** contém `row` com uma célula de título aninhada. Nas arquivadas observou-se `listitem` com célula direta. A grade principal pode continuar montada atrás das arquivadas. Use só o painel em primeiro plano. O título completo está no `title` do nome e as etiquetas nos títulos dentro do grupo de etiquetas da linha. Se houver indicação de mais etiquetas ocultas, verifique pela lista de etiquetas sem abrir o chat ou indique a limitação.
- Prefira a contagem acessível do **cabeçalho da linha**, inclusive no singular. Por exemplo, “1.977 mensagens não lidas” corresponde a 1977 mesmo com selo “999+”. Se só houver o selo, preserve “999+” como limite, ou `null` se não houver número legível. Use 0 apenas quando não há indicador de pendência. O filtro **Não lidas** conta conversas e serve de conferência, não de soma das mensagens.

## Coleta pela interface

Use o trecho abaixo no CUA com a aba em `aba` após verificar os papéis e atributos observados. Adapte à interface atual. Confirme principalmente se o título e os selos estão nas células esperadas. A leitura é restrita ao DOM renderizado. O exemplo usa a ordem visual pelo deslocamento vertical da linha. No layout observado, cada linha começa onde a anterior termina.

```js
const lerPainel = arquivadas => aba.playwright.evaluate(arq => {
  const seletor = arq ? '[role=listitem]' : '[role=grid][aria-label="Lista de conversas"] [role=row]'
  const linhas = [...document.querySelectorAll(seletor)].filter(e =>
    e.getBoundingClientRect().height && e.querySelector('[role=gridcell]'))
  if (!linhas.length) return []
  const painel = linhas[0].parentElement
  const inicio = painel.getBoundingClientRect().top
  return linhas.filter(e => e.parentElement === painel).map(e => {
    const celulas = [...e.querySelectorAll(arq ? '[role=gridcell]' : '[role=gridcell] [role=gridcell]')]
    const cab = celulas[0]
    const nome = cab?.querySelector('[title]')?.title
    if (!nome) throw Error('Confira a célula do nome')
    const texto = (cab.innerText || '').trim()
    const n = texto.match(/^([\d.\u00a0\u202f ]+)\s+mensage(?:m|ns) não lida(?:s)?(?:\s|$)/i)
    const selo = celulas.slice(1).map(c => c.innerText.trim()).find(t => /^[\d.]+\+?$/.test(t))
    const pendente = /não lid[ao]/i.test(texto.split('\n')[0]) ||
      !!e.querySelector('[aria-label*="não lid" i]')
    const numero = n ? Number(n[1].replace(/\D/g,'')) :
      selo?.endsWith('+') ? selo : selo ? Number(selo.replaceAll('.','')) : pendente ? null : 0
    const tags = [...e.querySelectorAll('[role=group] [title]')].map(t => t.title).filter(Boolean)
    const r = e.getBoundingClientRect()
    return {y:Math.round(r.top-inicio), fim:Math.round(r.bottom-inicio),
      dados:[nome,numero,tags.join(' | '),arq?'Arquivadas':'Principal']}
  }).sort((a,b) => a.y-b.y)
}, arquivadas)
```

1. Comece no topo. Para cada painel use uma nova coleção. Guarde as linhas pela posição relativa dentro do painel, nunca pelo nome. A sobreposição entre telas permite verificar a continuidade. Exemplo para acumular uma tela por chamada.

```js
function incorporar(mapa, lote) {
  if (!lote.length) throw Error('Verifique se a lista está vazia ou ainda carregando')
  for (const item of lote) {
    const anterior = mapa.get(item.y)
    if (anterior && (anterior.dados[0] !== item.dados[0] || anterior.fim !== item.fim))
      throw Error('A lista mudou de ordem. Recomece este painel.')
    mapa.set(item.y,item)
  }
  const ordem = [...mapa.values()].sort((a,b) => a.y-b.y)
  if (ordem[0].y !== 0 || ordem.some((r,i) => i && Math.abs(ordem[i-1].fim-r.y)>1))
    throw Error('Trecho ausente. Confira a rolagem e o início do painel.')
  return ordem.map(r => r.dados)
}
const posicoes = new Map()
let principal = incorporar(posicoes, await lerPainel(false))
```

2. Role uma página de cada vez com `aba.scroll([x,y],'down',1)` em coordenadas internas observadas na lista. Após cada ação, obtenha o estado atualizado com `await aba.getAXState({emit:false})` e atualize `principal = incorporar(posicoes, await lerPainel(false))`. Automatize a repetição em blocos. Confira se a última linha alcançou o fim da grade e o fim visível do painel, sem carregamento pendente. Se travar, examine o painel e a posição. Não declare cobertura completa por um lote repetido. Resolva saltos com passos menores. Se o layout não tiver posições contínuas, use índices de linha observados ou sobreposição de sequências verificadas.
3. Volte ao topo para abrir **Arquivadas** se incluídas. Repita com outro mapa, `lerPainel(true)` e a variável `arquivadas`. Confira se a lista rolável é a das arquivadas. Volte à lista principal. Compare a contagem de chats com pendências ao filtro pertinente. Se houver reordenação persistente, limite de sincronização ou trecho não verificável, identifique o resultado como parcial e explique o motivo. Não use totais antigos como expectativa fixa.

## Entrega

Para consultas curtas, responda diretamente com a tabela. Para uma lista longa ou arquivo solicitado, gere o HTML local filtrável com [tabela.py](../scripts/tabela.py). Respeite outro formato pedido. Mostre totais por lista, conversas com pendência e mensagens não lidas. Se houver limites ou quantidades desconhecidas, identifique a soma como mínima. O traço significa sem etiqueta visível.

- Se os dados já estiverem disponíveis como JSON local, use `python3 scripts/tabela.py /caminho/Conversas-WhatsApp.html < dados.json` a partir da pasta da skill. A entrada é um array de linhas de quatro campos. Escolha destino novo na pasta de trabalho.
- Se os dados estiverem apenas no CUA, use `python3 scripts/tabela.py /caminho/Conversas-WhatsApp.html --formulario`. O script fornece um endereço temporário em 127.0.0.1 com chave aleatória. Use só esse endereço em outra aba local do Chrome. Confira a origem, o campo **Dados JSON** e o botão **Salvar tabela**. Preencha o campo com `JSON.stringify([...principal,...arquivadas])` via `fill` e clique em salvar. Use arrays vazios para listas não solicitadas. Não coloque dados na URL, em sites externos ou na área de transferência. O servidor encerra após salvar ou expirar.
- Confira a resposta do script, o número de linhas, as somas por lista e a grafia de uma amostra com acentos e emojis. Se quiser comparar todos os registros, o código de conferência do script equivale a `[...JSON.stringify(linhas)].reduce((s,c)=>(Math.imul(s,31)+c.codePointAt(0))>>>0,0)` no CUA. Entregue um link local e indique a hora da coleta quando relevante. A tabela é estática.
