import io
import os
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from PIL import Image

load_dotenv()
client = genai.Client()

app = FastAPI(
    title="Agente Contábil - Extrator de Documentos",
    description="API de Document AI para extração estruturada de recibos e notas fiscais."
)

class NotaFiscalExtraida(BaseModel):
    estabelecimento: str = Field(description="Nome ou razão social da empresa emissora")
    cnpj_ou_identificador: str | None = Field(description="CNPJ ou registro fiscal, se visível")
    data_emissao: str | None = Field(description="Data da compra no formato DD/MM/AAAA")
    valor_total: float = Field(description="Valor total pago")
    categoria_contabil: str = Field(description="Classificação sugerida (ex: Alimentação, Transporte, Material de Escritório, Equipamentos TI)")
    itens: list[str] = Field(description="Lista resumida dos itens comprados")

@app.post("/extrair-nota/", response_model=NotaFiscalExtraida)
async def extrair_dados_nota(arquivo: UploadFile = File(...)):
    if not arquivo.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Por favor, envie um arquivo de imagem (JPG, PNG).")

    try:
        conteudo = await arquivo.read()
        imagem = Image.open(io.BytesIO(conteudo))

        resposta = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                imagem,
                "Analise este documento fiscal/recibo e extraia os dados contábeis estruturados com precisão."
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=NotaFiscalExtraida,
                temperature=0.1,
            ),
        )

        return NotaFiscalExtraida.model_validate_json(resposta.text)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar o documento: {str(e)}")
