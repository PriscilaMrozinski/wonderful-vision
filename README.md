# Projeto Wonderful Vision

Wonderful Vision é um projeto voltado à acessibilidade, desenvolvido como forma de aprendizado e exploração prática de tecnologias relacionadas a Inteligência Artificial, Visão Computacional, IoT e desenvolvimento web.

A proposta do projeto é estudar a criação de um sistema capaz de capturar imagens por meio de um dispositivo IoT e convertê-las automaticamente em descrições em áudio, auxiliando pessoas com deficiência visual a obter maior autonomia.

Atualmente, o projeto encontra-se em uma fase inicial de testes via navegador, onde a captura da imagem é feita manualmente, permitindo a validação das tecnologias, linguagens e integrações utilizadas.

O desenvolvimento do sistema tem como finalidade a experimentação e consolidação de conceitos técnicos, incluindo integração de APIs, comunicação entre sistemas, processamento de imagens e acessibilidade digital.   

---

## 🎯 Objetivo do projeto

O objetivo do projeto é estudar e aplicar conceitos de:

- Inteligência Artificial  
- Visão Computacional  
- Acessibilidade digital  
- Desenvolvimento web  

Integrando reconhecimento de imagens com conversão de texto em fala.

---

## 🛠️ Tecnologias e ferramentas utilizadas

- **Python**
- **Flask** (backend web)
- **OpenAI API** (descrição inteligente de imagens)
- **pyttsx3** (Text-to-Speech)
- **HTML** (interface web simples apenas para teste)
- **Base64** (codificação de imagens)

---

## Como executar o projeto

**Passo 1:**
Abra a pasta vision no VS Code ou pelo terminal: cd Documents/Fatec/vision

**Passo 2:**
Criar ambiente virtual (opcional): python -m venv venv
Ativar: source venv/Scripts/activate

**Passo 3:**
Instalar dependências: pip install flask openai pyttsx3

**Passo 4:**
Configurar a OpenAI API Key
Defina a variável de ambiente: export OPENAI_API_KEY="sua_api_key_aqui"

**Como gerar a chave:**
1. Acesse: https://platform.openai.com  
2. Clique em **View API keys**  
3. Clique em **Create new secret key**  
4. A chave será gerada no formato `sk-xxxxxxxx`  
⚠️ **Importante:** nunca subir a chave da sua API no GitHub.

**Passo 5:**
Executar o servidor: python app.py
Acesse o navegador.

---

#### “Happy coding!”

