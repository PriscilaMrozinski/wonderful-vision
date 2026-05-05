# Projeto Wonderful Vision

Nem todo projeto nasce de uma ideia técnica. Alguns começam com uma história.

Há alguns anos, convivi com uma colega de trabalho que carregava uma preocupação constante no olhar. Sua filha, ainda jovem, era cega. Mais do que a limitação da visão, o que definia sua rotina era a falta de autonomia, a dependência para tarefas simples, o receio de sair de casa e os obstáculos invisíveis que uma cidade impõe a quem não enxerga, algo que sua mãe acompanhava de perto, com preocupação constante.

Ela buscava uma solução que pudesse dar à filha algo que muitos de nós sequer percebemos que temos: a liberdade.
Um dos caminhos era conseguir um cão-guia. Mas a realidade é dura, poucos centros especializados, custos elevados e um acesso extremamente limitado.

Com o tempo, aquela história seguiu seu próprio caminho, deixando marcas e reflexões difíceis de ignorar.

Hoje, mesmo ainda em fase de aprendizado, é impossível não enxergar como a tecnologia pode abrir novas possibilidades. Soluções mais acessíveis, escaláveis e, muitas vezes, ao alcance de algo que já está nas mãos de quase todo mundo: um celular, uma câmera, uma conexão. Isso não substitui tudo. Não resolve tudo. Mas pode ser um começo.

Anos depois, olhando para trás, surge um pensamento inevitável: e se existissem alternativas mais acessíveis?
Quantas barreiras poderiam ser reduzidas?
Quantas pessoas poderiam conquistar mais autonomia no dia a dia?

É nesse ponto que nasce o Wonderful Vision. Um projeto que vai além do aprendizado, busca transformar conhecimento em diferencial, explorar como a tecnologia pode contribuir para tornar o mundo mais acessível.

Porque, no fim… quantas outras pessoas continuam precisando de soluções tecnológicas simples e eficazes como essa?

---

## Sobre o projeto

Wonderful Vision é um projeto experimental focado em acessibilidade, que explora a integração entre Inteligência Artificial, Visão Computacional e desenvolvimento web para criar uma solução capaz de capturar imagens e convertê-las em descrições em áudio. Atualmente em fase inicial de estudos, o projeto busca validar tecnologias, linguagens e integrações, com o objetivo de evoluir para uma ferramenta simples, acessível e capaz de contribuir com a autonomia de pessoas com deficiência visual.

---

## 🎯 Objetivo do projeto

O objetivo do projeto é aplicar conceitos de:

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

#### “Construindo algo que realmente importa, porque tecnologia também pode ser liberdade.”

