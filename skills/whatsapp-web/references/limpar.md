# Limpar uma conversa

O comando **Limpar conversa** remove o histórico não favorito do usuário. A conversa continua na lista e o usuário permanece no grupo. Não prometa apagar para os demais participantes.

## Preparar

1. Resolva o nome completo ou telefone indicado pelo usuário na conta atual. Procure na lista ou pela busca de conversas, incluindo arquivadas se pertinente. Distinga resultados de mensagens e contatos dos chats existentes. Uma linha visível isolada numa lista virtualizada não prova unicidade. Para nomes comuns ou incompletos, confira os resultados da busca. Em caso de homônimos, divergência ou dúvida, peça um identificador que permita distinguir o destino. Não use a posição, a etiqueta ou uma captura como único identificador.
2. Na linha identificada, use o menu de contexto ou **Mais opções** daquela conversa. Se usar o cabeçalho, confira o título do chat aberto. Escolha **Limpar conversa**. Não escolha excluir, sair, arquivar ou remover dos favoritos.
3. Leia o diálogo de confirmação. O título deve identificar exatamente o destino. Se estiver truncado, confira o nome acessível completo. Se ele não puder ser confirmado, cancele. Ative **Manter mensagens favoritas** somente se estiver desativado. Confirme o estado marcado no próprio diálogo (`[checked]`, `aria-checked="true"` ou equivalente inequívoco). Se ausente ou incerto, pare. **Adicionar aos favoritos** no menu se refere ao chat e não protege mensagens.
4. Antes do clique destrutivo, peça confirmação explícita e específica, conforme as regras do controle do navegador. Informe o nome completo, a possível irreversibilidade e a preservação das favoritas e da participação no grupo. Exemplo — “Posso limpar agora só o histórico de «nome», mantendo as mensagens favoritas e a conversa na lista? Essa remoção pode ser irreversível.” Deixe o diálogo preparado para a retomada conforme a ferramenta. Em caso de recusa, cancele. Uma autorização de outro teste não vale para este.

## Concluir após a confirmação

- Revalide a conta, o destino, a ação e a opção marcada imediatamente antes do clique. Se o diálogo sumiu **antes de qualquer tentativa de envio**, confira se a limpeza já ocorreu. Se houver evidência de que a limpeza segue pendente no mesmo destino (por exemplo, a mesma prévia anterior e o mesmo contador), reabra o menu e confira novamente a opção, que pode ter voltado a ficar desligada. Mensagens novas ou favoritas isoladas não bastam para concluir que a operação segue pendente. Em caso de dúvida, pare. A confirmação vale para essa mesma operação pendente. Se o alvo ou efeito mudar, pare e esclareça.
- Restrinja o botão final ao diálogo verificado e clique **uma única vez**. Exemplo de controle no CUA, após observar esses elementos na interface em português e receber a resposta afirmativa. Use o nome confirmado pelo usuário em `nome` e a aba ativa em `aba`. Adapte a pontuação só se observada na interface.

```js
const dialogo = aba.playwright.getByRole('alertdialog', {
  name: 'Deseja limpar a conversa "' + nome + '"?', exact: true
})
const manter = dialogo.getByRole('switch', {name: 'Manter mensagens favoritas', exact: true})
const limpar = dialogo.getByRole('button', {name: 'Limpar conversa', exact: true})
if (await dialogo.count() !== 1 || !await dialogo.isVisible() ||
    await manter.count() !== 1 || !await manter.isVisible() ||
    await manter.getAttribute('aria-checked') !== 'true' ||
    await limpar.count() !== 1 || !await limpar.isEnabled()) {
  throw Error('Interrompido antes de limpar. Confira o diálogo e as favoritas.')
}
await limpar.click({timeout: 3000})
```

- Observe a atualização. **Limpando conversa** indica processamento mesmo que o diálogo já tenha sumido. Aguarde **Conversa limpa** ou outra evidência inequívoca e confirme que o chat continua na lista ou na busca. Se houver erro, interrupção, demora ou dúvida após a tentativa, inspecione apenas o estado. Nunca repita o clique automaticamente. Relate o que ficou sem confirmação.
- Informe o destino e o resultado. Só informe um contador antes/depois se observado na linha correta. Favoritas ou mensagens novas podem continuar visíveis. Um contador zerado, sozinho, não comprova a limpeza nem quantas mensagens foram removidas.
