# Edição diária · Etapa 2

Continuação do roteiro em `SKILL.md`, que traz as regras gerais e a etapa 1. As regras do `CLAUDE.md` valem aqui.

# Etapa 2 · Edição

Começa quando Thiago avisar que escolheu. Se a conversa não for a da rotina, encontre a pauta do dia pela lista de artifacts (título `Global Village Pauta · <dia> de <mês>`).

## 5. Ler a escolha

- Leia a pauta com as ferramentas do Claude Docs: as tarefas marcadas são os fatos da edição, e os comentários dizem onde mudar o enfoque. O que Thiago disser na conversa vale por cima do documento.
- Se ele marcou menos de 3 ou mais de 5, ou nenhum fato fora do eixo, siga a escolha dele e registre isso em "Para revisar".
- Se a escolha pedir um texto que ainda não foi aberto, abra antes de escrever.
- Thiago pode pôr assuntos **em destaque**. Eles abrem a edição, antes dos outros fatos, com a marca "Em destaque" no título.
- Quando ele pedir vozes locais para um país (por exemplo, analistas israelenses sobre Israel), pesquise fontes daquele país com a lente da democracia liberal (institutos de democracia, jornais de referência, colunistas). Se estiverem fora da base, elas entram só na newsletter, nunca no feed do site, e vão listadas em "Para revisar" para Thiago decidir se entram na base.

## 6. Feed do site

- Crie a branch `conteudo/feed-<AAAA-MM-DD>` a partir da `main`.
- Acrescente no início de `ITEMS` as análises dos fatos escolhidos e as de "Também no período" que valem o feed, no formato dos itens existentes: `id`, `who` ou `pub`/`by`, `theme`, `fmt`, `src`, `date`, `lang`, `title`, `sum_en`, `sum`, `url`.
- Resumos atribuem a avaliação ao autor. Quando o enquadramento contraria a linha do projeto, acrescente `nota`, `nota_en` e, se houver, `nota_url`.
- Contexto regional. Registro em vigor tocado por um item do feed: proponha a nota do editor a partir do modelo em "Como tratar" do registro e acrescente o caso no topo de `conhecimento/casos.md`. Registro em validação ou em debate: não aplique e cite o caso em "Para revisar" com o id do registro. Reescreva `conhecimento/leituras-regionais.md` a partir do portal, mantendo o formato do arquivo, e acrescente em `conhecimento/casos.md` os casos registrados por curadores no portal que ainda não estão lá.
- Teste renderizado: sirva a pasta (`python3 -m http.server 8080`) e confira com Chrome headless (`--dump-dom`) o conteúdo dentro de `<main>` em `#inicio`, `#analises` e nos temas tocados. Nada de `undefined` e os itens novos visíveis.
- Commit, push e PR com título `Feed: <data>` e uma tabela de data, fonte, título e tema. Não faça merge.

## 7. Newsletter do dia

Crie um documento no Claude Docs chamado `Global Village Diário · <dia> de <mês>` com esta estrutura:

1. **Para revisar** (só para Thiago): o link da pauta, os fatos escolhidos e o tema de cada um, o que mudou em relação à pauta, leituras parciais, qualquer dúvida de enquadramento, os casos de contexto regional (aplicados ou só sinalizados) e os autores que voltaram a cair no mesmo registro.
2. **Edição em português**
   - Título `Global Village Diário · <dia da semana>, <dia> de <mês>` e a linha *Os fatos de ontem pela lente da democracia liberal, com o que as vozes que acompanhamos disseram.*
   - **Nota do editor**, logo depois da imagem e da linha de abertura, assinada por Thiago Padovan. Dois ou três parágrafos curtos, em primeira pessoa e num tom de conversa, como Thiago fala com quem o lê, sem formalidade de editorial. Ela diz por que esses assuntos importam hoje e o que os liga. Use a skill `thiago-framework` para a voz, sem citar os conceitos dele pelo nome. A nota é a voz do Global Village e segue a regra sobre Lula e o PT do `CLAUDE.md`.
   - Os assuntos em destaque, depois os demais fatos escolhidos. Cada fato tem um título com gancho (uma pergunta, uma tensão, uma imagem) e um ou dois parágrafos corridos, de até umas 200 palavras no total.
   - **Estilo (desde 26/11/2026).** Escreva como o Journal of Democracy. A edição diz diretamente o que tem a dizer, na voz do Global Village, e a referência entra como link no próprio trecho que ela sustenta, por exemplo "o governo [publicou pela primeira vez em anos o tamanho da dívida](url)". Não abra frases com "Para Fulano, na Fonte" nem repita o nome do veículo a cada informação. Não use blocos fixos ("O que aconteceu", "Por que importa", "O que dizem as vozes") nem lista de links no fim do fato. Quando uma avaliação é de uma pessoa específica e não um fato, diga o nome dela uma vez, com o link no trecho. Quando duas vozes divergem, conte a divergência no texto. Cada link leva ao texto que sustenta aquele trecho, e o que vier de fora da base vai citado em "Para revisar". O modelo é o Diário de 26/11 (https://claude.ai/artifact/6n5NicrQnae4XqZo3J9Vne).
   - O parágrafo explica antes de resumir. O leitor pode não saber quem são as pessoas, o que são as organizações e os veículos, onde fica um lugar ou como funciona uma regra (por exemplo, quem é Lina Attalah, o que é o Mada Masr e por que ele importa, o que faz um grande júri, quantos assentos são precisos para governar em Israel). Dê esse contexto em poucas palavras, dentro das próprias frases, e depois conte o que aconteceu e por que importa pela lente da democracia liberal. Contexto tirado de fora dos textos da base precisa de fonte, e o que não for confirmado vai em "Para revisar".
   - **O que vem aí**: a agenda curta dos próximos dias, com datas.
   - **A leitura do dia**: um texto para ler com calma, com duas ou três frases e o link no título do texto.
   - **Dicas para ver e ler** (desde 26/11/2026): uma ou duas recomendações de filme, série, livro, podcast ou documentário que conversem com a edição ou com a democracia liberal, cada uma com o título em negrito, o tipo e onde ver ou comprar entre parênteses, e um parágrafo curto no mesmo estilo dos fatos. Thiago pode indicar a dica do dia. Sem pedido dele, prefira os títulos da lista de filmes e séries do site (`AV` no `index.html`) e proponha os de fora em "Para revisar". Não repita uma dica das últimas três semanas.
   - Rodapé com uma frase de convite para assinar a seção do Global Village no Substack do Projeto Villa e a linha sobre a base inicial de leitores. O botão de assinatura Thiago insere no editor do Substack.
3. **English edition**, espelhando a portuguesa.

### Imagem do dia

Cada edição abre com uma imagem de 1200 × 600, no visual da marca, uma em português e outra em inglês.

- Escreva um título curto para o dia, de até umas 40 letras, que diga o fio comum dos fatos (exemplo: "Onde os holofotes chegam menos"). Faça a versão em inglês também. Sem travessão e sem dois-pontos.
- Gere as duas imagens com `python3 -I tools/imagem-edicao.py brand/newsletter/<AAAA-MM-DD>-pt.png "<dia> de <mês> de <ano>" "<título>" "<fato 1>" "<fato 2>" ...` e o mesmo comando para `-en.png`, com a data em inglês ("October 28, 2026"). Cada fato entra com o seu título curto, de até umas 50 letras.
- Abra as duas imagens e confira que nenhum texto ficou cortado ou sobreposto. Se ficou, encurte e gere de novo.
- Suba as duas para o documento do dia (Artifact `publish` com `asset: true` e a URL do documento), crie um blob para cada uma e insira cada imagem logo abaixo do título da sua edição. O texto alternativo repete a data, o título e os fatos.
- Inclua os dois arquivos no commit do PR do feed.

A posição do Global Village fica na nota do editor do topo. Se um fato pedir essa posição de forma específica, ela entra numa frase no próprio parágrafo, com a mesma regra da nota do editor dos itens.

Quando houver mais de cinco fatos, a imagem do dia leva os destaques e os fatos que melhor representam o resto, porque o molde comporta cinco. Diga em "Para revisar" quais ficaram de fora da imagem.

Textos em português seguem as regras do `CLAUDE.md`: sem travessões, sem dois-pontos como recurso de estilo, sem frases fragmentadas, tríades anafóricas, paralelismos negativos e transições polidas.

## 8. Relato da etapa 2

Antes do relato, acrescente no topo de `conhecimento/pautas-recentes.md` a edição do dia, no formato do arquivo, e inclua o arquivo no commit do PR do feed. Edições especiais (dossiês) também entram. Apague as entradas com mais de três semanas.

Termine com um resumo curto para Thiago: os fatos da edição, o título da imagem do dia, os casos de contexto regional, o link do PR e o link do documento.
