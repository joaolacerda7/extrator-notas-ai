# Agente Contábil - Extrator de Documentos (Document AI)

API REST desenvolvida em Python e FastAPI para extração estruturada e classificação automática de recibos e notas fiscais utilizando Inteligência Artificial Multimodal (Google Gemini) e validação rigorosa de esquemas via Pydantic.

## Arquitetura e Tecnologias
- **Backend:** Python, FastAPI, Uvicorn
- **Document AI / LLM:** Google GenAI SDK (`gemini-3.5-flash-lite`) com Structured Outputs
- **Validação de Dados:** Pydantic v2
- **Infraestrutura:** Docker (ambiente Linux)

## Como executar localmente
1. Clone o repositório e crie o ambiente virtual:
   - Linux/macOS: `python3 -m venv venv && source venv/bin/activate`
   - Windows: `python -m venv venv && .\venv\Scripts\activate`
2. Instale as dependências:
   `pip install -r requirements.txt`
3. Crie um arquivo `.env` na raiz com sua chave:
   `GEMINI_API_KEY=sua_chave_aqui`
4. Inicie o servidor e acesse `http://127.0.0.1:8000/docs`:
   `uvicorn main:app --reload`

## Metodologia de Desenvolvimento
Este projeto foi desenvolvido aplicando práticas de **AI Coding**, utilizando LLMs para estruturação de código, validação de contratos de API (schemas) e documentação técnica.