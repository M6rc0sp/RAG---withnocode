## Como instalar

```bash
pip install -r requirements.txt
```

## Como usar

Primeiro tem que configurar as chaves de API no .env, renomeando o arquivo .env.example para .env, estamos usando o LangSmith, Gemini e Unstructured.
Unstructured foi necessário para ler os arquivos, o Gemini foi o modelo de IA para responder e o LangSmith para criar os prompts e monitorar.

Depois disso configurado, é só colocar os arquivos para alimentar o conhecimento especíifico desejado na pasta docs, rodar o main.py e fazer a pergunta que quiser.

Para rodar o main.py:

```bash
python main.py
```

## Como funciona

Quando executar ele vai ler os arquivos que estiverem na pasta 'docs' e gerar vários chunks de informações com o text_splitter, depois vai vetorizar e fazer uma pergunta para fazer a similaridedade da pergunta com os dados dos arquivos, como o k=3 ele vai selecionar os 3 chunks mais similares e colocar de contexto para a resposta.


ref.:
https://docs.langchain.com/oss/python/langchain/rag
https://docs.langchain.com/oss/python/integrations/document_loaders/unstructured_file#installation-for-local
https://docs.unstructured.io/api-reference/legacy-api/partition/sdk-python
https://docs.langchain.com/langsmith/manage-prompts-programmatically#use-a-prompt-without-langchain