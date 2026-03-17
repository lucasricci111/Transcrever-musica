import os
import whisper
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Configuração do CORS (para o Chrome aceitar a resposta)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Carrega o modelo (pode demorar um pouco na primeira vez)
model = whisper.load_model("tiny")

@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    temp_filename = "temp_audio.m4a"
    
    try:
        # Salva o arquivo temporariamente
        with open(temp_filename, "wb") as f:
            f.write(await file.read())

        # 1. Transcreve o Original (Português)
        result = model.transcribe(temp_filename)
        texto_original = result["text"]

        # 2. Gera a Tradução (Inglês)
        result_translation = model.transcribe(temp_filename, task="translate")
        texto_traduzido = result_translation["text"]

        return {
            "lyrics": texto_original,
            "translation": texto_traduzido
        }

    except Exception as e:
        print(f"Erro: {str(e)}")
        return {"error": str(e)}
        
    finally:
        # Remove o arquivo temporário para não ocupar espaço
        if os.path.exists(temp_filename):
            os.remove(temp_filename)