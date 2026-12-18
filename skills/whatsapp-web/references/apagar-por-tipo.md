# Apagar somente texto ou fotos

Use este procedimento para a conversa indicada. **Apenas texto** abrange mensagens de texto sem anexos. **Apenas fotos** abrange mensagens de foto identificáveis. Preserve favoritas e, por padrão, preserve fotos com legenda, álbuns mistos, vídeos, GIFs, áudios, figurinhas, documentos, cartões, prévias e itens ambíguos.

## Selecionar e revisar

1. Confirme a conversa e o tipo. Se for necessário abrir o chat, considere que isso pode marcar mensagens como lidas. Para nomes ambíguos, confirme um identificador, como um telefone. Considere somente os itens carregados pelo WhatsApp Web. Se a interface indicar histórico incompleto, informe o alcance.
2. No cabeçalho da conversa, abra **Mais opções → Selecionar mensagens**. Comece com zero itens marcados. Use as caixas de cada mensagem no painel do chat. O seletor `[data-testid^="conv-msg-"][data-id]` delimita a mensagem no layout observado. O controle **Abrir imagem** com `data-testid="image-thumb"` identifica uma foto. O texto simples tem `[data-pre-plain-text]` com o corpo textual e nenhum anexo. Reveja cada item. Uma prévia, emoji, texto citado ou legenda dentro de outro tipo de mensagem é insuficiente para classificar o item inteiro.
3. Para checar se uma mensagem é favorita, observe o indicador ou selecione apenas o item e confira a ação da barra. **Favoritar** habilitado indica que ainda não é favorita. Um comando para remover dos favoritos ou uma verificação inconclusiva indica que o item deve ficar fora da seleção. Marcadores de chat favorito na lista lateral têm outra finalidade.
4. Compare as caixas marcadas com a quantidade nativa. Informe ao usuário a conversa, o tipo e a quantidade do trecho revisado. Peça confirmação específica imediatamente antes da ação irreversível. Ao usar o navegador, siga as regras vigentes de confirmação. Se o usuário cancelar, use **Cancelar seleção**.

## Apagar e conferir

- Revalide a conversa, a seleção e a quantidade. Use o botão **Apagar** da seleção somente quando puder validar o alcance do comando. No diálogo, use **Apagar para mim**. Se só houver **Apagar para todos**, o diálogo for incerto ou o número divergir, cancele.
- Confirme a retirada dos itens selecionados e a presença de um item de controle quando houver. Se a interface interromper a ação ou o resultado ficar incerto, inspecione antes de qualquer nova tentativa.
- **Limpar conversa** fica reservado à limpeza integral. Para fotos com legenda, a exclusão remove a mensagem com a legenda. Combine esse alcance com o usuário antes de incluí-las.

No Plug Zap, abra a conversa, escolha **Apenas texto** ou **Apenas fotos** e clique em **Selecionar para apagar**. A extensão prepara a seleção no trecho carregado. O usuário revisa a seleção e confirma no WhatsApp.
