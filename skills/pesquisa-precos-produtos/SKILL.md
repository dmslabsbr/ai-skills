---
name: pesquisa-precos-produtos
description: Pesquisa e compara preços de produtos físicos em lojas online para compra no Brasil. Use para encontrar onde comprar, conferir ofertas ou comparar o custo de um produto entre lojas, com frete por CEP, links diretos, tabela no chat e relatório HTML.
---

# Pesquisa de preços de produtos

## Escolher o navegador e confirmar o CEP

Comece cada nova pesquisa perguntando “Você prefere que eu use o navegador já aberto no seu computador ou o navegador interno do Codex?”. Aguarde a resposta antes de abrir sites ou pesquisar. Se o usuário já indicou o navegador no pedido, siga a escolha. Mantenha-a nos refinamentos da mesma busca.

Se houver vários navegadores externos abertos e a escolha estiver ambígua, pergunte qual usar. Abra as lojas em novas abas no navegador escolhido. Se ele estiver inacessível, explique a limitação e peça autorização antes de trocar.

Depois de definir o navegador, verifique se o usuário já forneceu o CEP para esta entrega. Se faltar, pergunte “Qual é o CEP de entrega para calcular o frete e o prazo?” e aguarde a resposta antes da pesquisa. Aceite oito dígitos com ou sem hífen. Confirme um CEP incompleto ou ambíguo. Mantenha o CEP nos refinamentos da mesma entrega. Ignore os CEPs sugeridos automaticamente pelas lojas. Se o usuário preferir seguir sem CEP, pesquise e sinalize frete e prazo pendentes.

## Identificar o produto

Extraia do pedido a marca, o modelo ou código, a variante, a quantidade e as restrições relevantes, como voltagem, capacidade ou compatibilidade. Pergunte só o que faltar para distinguir produtos incompatíveis. Para pedidos genéricos, identifique cada modelo na comparação. Em cada oferta, confira se a loja aplicou o CEP fornecido e a quantidade pedida antes de registrar o frete e o prazo. Se a loja exigir login ou não permitir simular a entrega, indique a pendência. Omita o CEP completo do relatório, do nome do arquivo e dos links compartilhados.

## Consultar as lojas

Sempre pesquise no Mercado Livre, na KaBuM! e na Amazon Brasil. Inclua também o AliExpress para eletrônicos ou peças pequenas. Para **pneus**, pesquise também nas cinco lojas especializadas **PneuFree**, **PneuStore**, **Achei Pneus**, **PneuBest** e **Atacadão Pneus**. Outras lojas podem complementar a pesquisa.

| Loja | Como conferir |
| --- | --- |
| [Mercado Livre](https://www.mercadolivre.com.br/) | Aceite apenas ofertas locais com envio confirmado do Brasil. Aplique o filtro de origem nacional quando disponível e confira o anúncio. Exclua produtos identificados como importados, compras internacionais e ofertas com origem de envio incerta. O selo Full, o preço em reais ou o prazo curto, isoladamente, são insuficientes. |
| [KaBuM!](https://www.kabum.com.br/) | Confira quem vende e entrega o item e a condição do preço à vista. |
| [Amazon Brasil](https://www.amazon.com.br/) | Confira a variante, o vendedor e eventuais condições de desconto, como assinatura Prime. |
| [AliExpress](https://www.aliexpress.com/) | Selecione entrega no Brasil e a variante exata. Confira quantidade, origem, frete e impostos. Destaque descontos exclusivos de primeira compra. |
| [PneuFree](https://www.pneufree.com.br/) | Busque por largura, perfil e aro. Confira preço por unidade ou kit, frete ao destino e eventuais condições de entrega em centro de montagem. |
| [PneuStore](https://www.pneustore.com.br/) | Busque pela medida, confira o modelo e compare o preço direto com o dos marketplaces. |
| [Achei Pneus](https://www.acheipneus.com.br/) | Pesquise pela medida e confira os índices de carga e velocidade da variante anunciada. |
| [PneuBest](https://www.pneubest.com.br/) | Pesquise pela medida e confira a quantidade de pneus por oferta e o preço unitário. |
| [Atacadão Pneus](https://www.atacadaopneus.com.br/) | Pesquise pela medida e verifique se o preço depende da quantidade ou da forma de pagamento. |

Para pneus, confira medida, índices de carga e velocidade e requisitos como XL ou run flat conforme o veículo e o pedido. Informe a referência usada. Se precisar do ano ou da versão para confirmar compatibilidade, explicite a dúvida. Diferencie o valor de um jogo anunciado da projeção por multiplicação. Só some a montagem se estiver incluída no pedido e tiver preço confirmado.

Abra cada oferta candidata e confirme estoque, vendedor, produto, condição e preço na página do item. Descarte acessórios vendidos no lugar do produto, variantes incompatíveis e anúncios esgotados. Se faltar resultado, tente o código do fabricante ou outra grafia. Continue nas demais lojas se uma delas bloquear a consulta.

Registre o link direto observado para cada anúncio. Se a URL perder a variante ou o vendedor, indique qual opção selecionar. Registre o valor integral em reais e a forma de pagamento. Diferencie Pix, total parcelado e descontos condicionais. Só aplique cupons confirmados para aquela oferta. Limite a atividade à consulta.

## Entregar a tabela no chat e o arquivo HTML

Em toda pesquisa, produza **as duas entregas** com os mesmos dados, inclusive nas revisões. Mostre a tabela completa na conversa e forneça um link clicável para o arquivo HTML salvo na área de trabalho da conversa. Informe a data, os critérios, o melhor preço comparável, as limitações e o motivo de cada loja sem oferta válida. Se não houver ofertas, entregue a tabela vazia com a explicação nas duas versões.

Use uma linha por oferta verificada com link direto, vendedor, variante, valor para a quantidade solicitada, pagamento, frete, impostos extras, total e prazo. Compare quantidades equivalentes. Ordene pelo custo entregue, somando apenas cobranças adicionais. Valores desconhecidos deixam o total incompleto. Se todos estiverem incompletos, destaque o menor preço dos produtos. Identifique empates. Quando fotos ajudarem ou forem pedidas, mostre as imagens reais da variante com legenda e link, ou vincule a galeria do anúncio.

### Gerar as duas versões

Prepare um JSON temporário com os dados abaixo. O [gerador](scripts/relatorio.py) usa o [modelo HTML](assets/relatorio.html) incluído na skill. Execute `python3 scripts/relatorio.py dados.json comparacao-produto-AAAA-MM-DD.html` usando o caminho do script relativo a esta skill e caminhos absolutos para entrada e saída. Use o Markdown impresso pelo script na resposta. Confira o arquivo e os links antes de entregá-lo.

```json
{
  "titulo": "Produto ou medida",
  "data": "DD/MM/AAAA",
  "criterios": "Quantidade, variantes e condições de comparação",
  "ofertas": [
    {
      "loja": "Loja", "vendedor": "Vendedor", "produto": "Modelo e variante",
      "url": "https://loja.example/item", "preco": 100.00, "pagamento": "Pix",
      "frete": null, "impostos": 0, "prazo": null, "detalhes": "Condições relevantes"
    }
  ],
  "notas": ["Lojas sem oferta, restrições ou critérios adicionais"]
}
```

Use valores numéricos em reais. Em `preco`, registre o subtotal da quantidade comparada. Indique preço unitário, tamanho de kits e parcelamento em `detalhes` quando relevantes. Use zero para frete gratuito confirmado ou ausência de cobrança adicional e `null` para custo desconhecido. O campo opcional `foto` aceita a URL pública da imagem do anúncio quando a exibição for permitida.

Se o ambiente só fornecer o manual ou faltar Python, gere diretamente a tabela Markdown e um HTML autônomo em português, com estilo incorporado, resumo do menor preço, tabela legível em celular e na impressão, links diretos, fotos pertinentes e notas. Escape os textos e aceite apenas links HTTP ou HTTPS. Salve e entregue o arquivo mesmo nesse caso.
