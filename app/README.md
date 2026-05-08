Objetivo: Aplicação que implemente o padrão RAG E ReAct para gerar informação de um livro contendo quatro módulos sobre determinada área de conhecimento.

 ## fluxo Agente RAG:
  Entrypoint: starter_rag_node
  usuário pergunta
   - thread é criada ( user_id(random), message_list, created_at, last_interaction,  metadata: scoring(dict[str, float]),      user_feedback), 
   - Cada etapa **incrementa** um passo(step),  **altera** o current_node no AgentState, registra a mensagem do usuário e a resposta do modelo em message_list, e os metadados de cada etapa (score, módulo utilizado, etc) em metadata.
   
   - Query_builder_Node avalia a intenção do usuário e gera uma query adequada.
   
   - Retriever_Node chama a tool de busca, coleta os metadados e decide quais módulos são mais relevantes para responder a pergunta   a partir de um score(se o score for  for menor que 0.6, outros módulos são selecionados)
   
   - Search_tool contém a lógica sobre onde buscar a coleção, busca por similaridade, retornar os top chunks)
   
   - Generator_Node recebe os chunks, cria uma "intent" baseada na query gera a resposta, e registra o módulo utilizado, score: resposta, busca e outros metadados.
   - O END POn streama a resposta para o usuário, implementa interrupção de geração de resposta, abre uma interface de inserção para o usuário finalizar o loop com feedback positivo ou negativo, registra a satisfação do usuário com a resposta dada, e envia todos os metadados para o banco de dados.

o Agente Rag deve: 
- Implementar um nó supervisor que coordene a interação entre os módulos, e o usuário, e o modelo de linguagem, registar os passos
histórico de mensagens, ao iniciar, criar o id da thread usando prefixos do usuário histórico de mensagens vazio(dicionário aninhado), e ir preenchendo com as mensagens do usuário, das LLMS.
- um nó de triagem para avaliar a pergunta inicial do usuário, verificar as skills  frontmatter ndo yaml.
- implementar checkpointer(sqlitesSavver) e persisttir a memória em um banco sqlite com outros metadados envolvendo score, e assim possibilitar reuso dos dados para outros projetos ou melhorias das respostas.
- Se a pergunta cruza módulos, o ReAct deve ser capaz de chamar múltiplas ferramentas de busca em paralelo.
- no secundário de routing especializado em decidir qual módulo é mais relevante pra pergunta, se é necessário ajuda de um ou mais módulos externos que foram indexados, e qual é a resposta mais relevante para a pergunta. 
- O agente ReAct deve: decidir quais ações tomar, como buscar informação em um módulo, ou buscar informação em um módulo externo, ou responder a pergunta. e  deve ser capaz de lidar com perguntas que exigem múltiplas etapas de raciocínio 

o Nó Final irá  streamar a resposta Para o usuário, implementar interrupção de geração de resposta, abrir uma interface de inseração para o usuário finalizar o loop com o feedback entre 1: positivo, 2: negativo, registrar a satisfação do usuário com a resposta dada, enfim enviar todos os metadados para o banco de dados.


tabelas Sqlite:
- threads: id, user_id created_at, updated_at, timestamp, score, satisfaction, current_step, current_node, module_used
-FK messages: id, thread_id, model_response, user_message, timestamp
- metadata: id, thread_id, key, value

coleções chromadb pra cada módulo, e perguntas e respostas 


Agent_state:
- thread_id
- current_step
- current_node
- message_history
- max_retries Field(Default=3)
- metadata (dict[str, Any])

Metadados e estados:

- score da pergunta com a intenção do usuário e do resultado da busca por similaridade 
- satisfação ou reprovação do usuário
- thread_id
- histórico de mensagens
- passo atual do agente
- módulo utilizado para responder a pergunta

padrões: self-reflection, parallel tool use, ReAct, RAG



Pontos de atenção: 
- como enviar o evento "resume" pro grafo via CLI
-  Usar Annotated para  evitar sobrescrever o histórico
- Max retries pra evitar looping infintio
- THRESHOLDS PARA BUSCA MULTI-MÓDULOS


![image.png](attachment:image.png)

