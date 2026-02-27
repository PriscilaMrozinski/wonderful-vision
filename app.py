# ==============================
# Bibliotecas utilizadas
# ==============================

# Flask -> cria o servidor web
# render_template -> carrega HTML
# request -> recebe a imagem do formulário
from flask import Flask, render_template, request

# OpenAI -> IA que descreve imagens
from openai import OpenAI

# Base64 -> converte imagem em texto
import base64

# Função que converte texto em fala
from tts import falar_texto


# ==============================
# Criação da aplicação
# ==============================

app = Flask(__name__)


# ==============================
# Configuração da OpenAI
# ==============================

# Aqui eu coloco minha API Key (não subir no GitHub)
# Criar variável de ambiente! 
client = OpenAI(
    api_key="coloque_aqui_codigo"
)


# ==============================
# Página inicial
# ==============================

@app.route("/")
def index():
    # Abro a página HTML no navegador
    return render_template("index.html")


# ==============================
# Upload da imagem
# ==============================

@app.route("/upload", methods=["POST"])
def upload():
    # Recebo a imagem enviada pelo usuário
    imagem = request.files["imagem"]

    # Salvo a imagem localmente
    caminho_imagem = "imagem.jpg"
    imagem.save(caminho_imagem)

    # ==============================
    # Converto a imagem para Base64
    # ==============================

    # Abro a imagem em modo binário
    with open(caminho_imagem, "rb") as img:
        imagem_base64 = base64.b64encode(img.read()).decode("utf-8")

    # Formato exigido pela OpenAI (MUITO IMPORTANTE)
    imagem_para_api = f"data:image/jpeg;base64,{imagem_base64}"

    # ==============================
    # Envio para a IA
    # ==============================

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        # Texto pedindo descrição acessível
                        "type": "input_text",
                        "text": "Descreva a cena desta imagem para uma pessoa cega, de forma simples e clara."
                    },
                    {
                        # Imagem em Base64 no formato correto
                        "type": "input_image",
                        "image_url": imagem_para_api
                    }
                ]
            }
        ]
    )

    # Texto final gerado pela IA
    descricao = response.output_text

    # ==============================
    # Texto → Fala
    # ==============================

    falar_texto(descricao)

    # Retorno o texto no navegador
    return descricao


# ==============================
# Inicia o servidor
# ==============================

if __name__ == "__main__":
    app.run(debug=True)