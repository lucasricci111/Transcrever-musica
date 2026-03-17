# Lyric Transcriber 🎵

Uma aplicação web para transcrição e tradução automática de áudios usando inteligência artificial.

## 📋 Descrição

**Lyric Transcriber** é um projeto que permite:
- 📝 Transcrever áudios para texto em português
- 🌍 Traduzir automaticamente para inglês
- 🚀 Interface moderna e intuitiva
- ⚡ Processamento rápido com IA

## 🏗️ Estrutura do Projeto

```
lyric-transcriber/
├── backend/
│   └── app.py              # API FastAPI com endpoint de transcrição
├── frontend/
│   └── index.html          # Interface web (HTML/CSS/JavaScript)
└── README.md              # Este arquivo
```

## 🔧 Tecnologias Utilizadas

### Backend
- **FastAPI** - Framework web assíncrono
- **Whisper** (OpenAI) - Modelo de transcrição e tradução de áudio
- **CORS Middleware** - Para comunicação entre frontend e backend
- **Python 3.x**

### Frontend
- **HTML5** - Estrutura
- **CSS3** - Estilização com design moderno
- **JavaScript (Vanilla)** - Interatividade e requisições HTTP
- **Design responsivo** - Adapta-se a diferentes telas

## 📋 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)
- Navegador web moderno (Chrome, Firefox, Edge, Safari)

## 🚀 Como Instalar e Usar

### 1. Clonar ou Extrair o Projeto
```bash
cd lyric-transcriber
```

### 2. Instalar Dependências
```bash
# Criar ambiente virtual (opcional mas recomendado)
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

# Instalar as dependências
pip install fastapi whisper python-multipart uvicorn
```

### 3. Executar o Backend
```bash
cd backend
python -m uvicorn app:app --reload
```

O servidor estará disponível em `http://127.0.0.1:8000`

### 4. Abrir o Frontend
Abra o arquivo `frontend/index.html` em seu navegador web:
- Clique duas vezes no arquivo, ou
- Use um servidor local (recomendado): `python -m http.server 8001`
- Acesse `http://localhost:8001/frontend/`

## 💡 Como Usar

1. **Abra a aplicação** no navegador
2. **Selecione um arquivo de áudio** (formatos: MP3, WAV, M4A, etc.)
3. **Clique em "GERAR TRANSCRIÇÃO"**
4. **Aguarde** enquanto a IA processa o áudio
5. **Veja o resultado** com:
   - 🇧🇷 Transcrição original em português
   - 🇺🇸 Tradução para inglês
6. **Copie o texto** usando o botão "Copiar"

## 🎨 Interface

A aplicação possui uma interface moderna com:
- Tema escuro profissional
- Cores vibrantes (roxo e verde)
- Design responsivo
- Indicadores visuais de carregamento
- Botões intuitivos

## 📡 Endpoints da API

### POST `/transcribe`
Transcreve e traduz um arquivo de áudio.

**Request:**
- Content-Type: `multipart/form-data`
- Parâmetro: `file` (arquivo de áudio)

**Response:**
```json
{
  "lyrics": "texto transcrito em português",
  "translation": "texto traduzido para inglês"
}
```

**Exemplo com cURL:**
```bash
curl -X POST -F "file=@audio.mp3" http://127.0.0.1:8000/transcribe
```

## ⚙️ Configuração

### Modelo Whisper
Atualmente configurado com o modelo `tiny` para melhor performance.
Para maior precisão, você pode alterar em `backend/app.py`:
```python
model = whisper.load_model("tiny")  # Opções: tiny, base, small, medium, large
```

### CORS
O backend está configurado para aceitar requisições de qualquer origem. Para produção, ajuste em `backend/app.py`:
```python
allow_origins=["http://seu-dominio.com"]
```

## 🐛 Troubleshooting

### A transcrição está lenta
- Use o modelo `tiny` (padrão) para melhor performance
- Modelos maiores (`small`, `medium`) oferecem melhor precisão mas são mais lentos

### Erro de CORS
- Certifique-se de que o backend está rodando em `http://127.0.0.1:8000`
- Verifique se a URL no `frontend/index.html` está correta

### Arquivo não é reconhecido
- Tente formatos comuns: MP3, WAV, M4A, FLAC
- Reduza o tamanho do arquivo se necessário

## 📝 Dependências

```
fastapi>=0.104.0
uvicorn>=0.24.0
python-multipart>=0.0.6
openai-whisper>=20231117
```

Instale todas com:
```bash
pip install -r requirements.txt  # Se existir
# Ou manualmente:
pip install fastapi uvicorn python-multipart openai-whisper
```

## 🎯 Funcionalidades Futuras

- [ ] Suporte a mais idiomas
- [ ] Histórico de transcrições
- [ ] Edição de texto transcrito
- [ ] Exportar em múltiplos formatos (PDF, SRT, VTT)
- [ ] Autenticação de usuários
- [ ] Dashboard com estatísticas

## 📄 Licença

Este projeto é fornecido como está, sem licença específica definida.

## 👤 Autor

Desenvolvido como projeto de transcrição inteligente de áudios.

## 🤝 Contribuições

Sinta-se livre para sugerir melhorias e reportar bugs!

---

**Última atualização:** 17 de março de 2026
