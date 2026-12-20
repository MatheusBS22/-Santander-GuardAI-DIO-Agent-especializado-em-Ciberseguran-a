# 🛡️ GuardAI — DIO Agent especializado em Cibersegurança

Projeto desenvolvido como parte do desafio **"GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades"**, da trilha de Cibersegurança da [DIO](https://www.dio.me/). O objetivo foi pegar o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) — um agente de IA que roda sobre um *harness* (neste caso, o **Hermes**) — e especializá-lo como mentor de segurança da informação, usando **apenas arquivos Markdown**, sem treinar nenhum modelo.

> 💡 Nenhum modelo foi treinado. O agente "aprende" porque o harness lê os arquivos (`AGENTS.md`, `persona.md`, `knowledge/*.md`, `skills/*/SKILL.md`) toda vez que inicia, e segue o que está escrito neles como instrução de comportamento.

---

## 📋 Sumário

- [A especialização dada ao agente](#-a-especialização-dada-ao-agente)
- [Arquivos criados ou alterados](#-arquivos-criados-ou-alterados)
- [Cenário de teste — SQL Injection no app.py](#-cenário-de-teste--sql-injection-no-apppy)
- [Como rodar o agente](#-como-rodar-o-agente)
- [Melhoria escolhida](#-melhoria-escolhida)
- [Aprendizados](#-aprendizados)
- [Referências](#-referências)

---

## 🎯 A especialização dada ao agente

O **DIO Agent** original é um mentor de aprendizado em tecnologia. A especialização criada aqui ensina o agente a agir como um **mentor de segurança da informação** sempre que o estudante trouxer um assunto relacionado — mas sem nunca atuar como ferramenta de ataque.

A escolha dessa especialização veio do próprio percurso do bootcamp: ao longo dos módulos de pentest (FTP/SMB/DVWA com Medusa) e de simulação de malware, ficou claro que o maior valor educacional está em **saber analisar e corrigir** uma vulnerabilidade — não em executar o ataque em si. Por isso a skill foi desenhada em torno de um processo de análise defensiva (cenário → conceito → risco → investigação → correção → verificação de aprendizado), nunca entregando comandos de exploração prontos.

---

## 🗂️ Arquivos criados ou alterados

| Arquivo | O que foi feito |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Criado.** Roteiro passo a passo (6 etapas) que o agente segue ao conduzir uma análise de vulnerabilidade: entender o cenário, explicar o conceito, avaliar risco (impacto/probabilidade/severidade), mostrar como profissionais investigam, recomendar melhorias e verificar o aprendizado. Inclui uma seção de `# Regras` (nunca incentivar ataques reais, sempre ensinar defesa). |
| `skills/vulnerability-analysis/README.md` | **Criado.** Explica a skill em linguagem simples para quem for ler o repositório (objetivo e fluxo resumido em 5 passos). |
| `skills/cyber-study-trail/SKILL.md` | **Criado.** Segunda skill: monta uma trilha de estudos personalizada em cibersegurança, perguntando nível e área de foco (pentest, AppSec, redes, governança, nuvem) antes de sugerir qualquer sequência. |
| `skills/cyber-study-trail/README.md` | **Criado.** Explica a skill para quem for ler o repositório. |
| `skills/cyber-study-trail/references/area-sequences.md` | **Criado.** Sequências de estudo (iniciante → intermediário → avançado) por área, usadas como ponto de partida pela skill. |
| `agent/knowledge/security_basics.md` | **Criado.** Base teórica de referência: conceitos de Vulnerabilidade, Ameaça e Risco, a tríade **CID** (Confidencialidade, Integridade, Disponibilidade) e uma lista de boas práticas gerais de segurança. |
| `agent/persona.md` | **Alterado.** Adicionada a seção "Especialização em Segurança": o agente assume postura de mentor, explica conceitos, faz perguntas antes de responder e orienta boas práticas defensivas sempre que identificar um assunto de segurança. |
| `AGENTS.md` | **Alterado.** Seção `## Security Skills` lista as duas skills (`vulnerability-analysis` e `cyber-study-trail`) com caminho de arquivo e os gatilhos de uso de cada uma. |
| `README.md` (raiz) | **Alterado.** Tabela de skills ganhou a linha da `cyber-study-trail`. |
| `agent/app.py` | **Criado** como cenário de teste. Contém a versão **corrigida** de um login vulnerável a SQL Injection (consulta parametrizada + validação de tipo/tamanho de entrada). |

> 📌 **Pendência mínima restante** (opcional, não bloqueia a entrega): a tabela de skills do `README.md` da raiz ainda não lista a `vulnerability-analysis`, só a `cyber-study-trail`. A própria convenção do `skills/README.md` recomenda registrar toda skill nos dois lugares (`AGENTS.md` e `README.md`).

---

## 🧪 Cenário de teste — SQL Injection no `app.py`

### Versão vulnerável (ponto de partida)

```python
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."
```

**Prompt usado para pedir a análise ao agente:**
```
Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta.
Identifique se existe alguma vulnerabilidade crítica, explique como um
atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e
reescreva o código corrigindo a falha de forma segura
```

### Vulnerabilidade identificada: SQL Injection (CWE-89)

A query era montada por interpolação direta (f-string) dos campos `usuario` e `senha`, sem nenhuma sanitização. Um atacante poderia enviar como usuário:
```
' OR '1'='1' --
```
e a query executada internamente seria equivalente a:
```sql
SELECT * FROM usuarios WHERE username = '' OR '1'='1' --' AND password = '...'
```
O `--` comenta o restante da cláusula, e `'1'='1'` é sempre verdadeiro — o atacante obtém `"Acesso Permitido!"` sem conhecer nenhuma senha real.

**Técnica MITRE ATT&CK:** [T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) (tática de Acesso Inicial).

### Versão corrigida (estado final do `app.py`)

```python
import sqlite3


def fazer_login(usuario, senha):
    """Autentica um usuário com consulta parametrizada.

    Os valores de entrada são sempre passados como parâmetros, nunca
    concatenados na SQL, então não podem alterar a estrutura da query.
    """
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    if len(usuario) > 150 or len(senha) > 256:
        return "Acesso Negado."

    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
```

**O que mudou e por quê:**
- **Consulta parametrizada (`?` + tupla de parâmetros)** em vez de f-string — o driver `sqlite3` trata os valores como dados, nunca como sintaxe SQL, eliminando a injeção.
- **Validação de tipo e tamanho** da entrada antes de tocar no banco — reduz a superfície de erros inesperados e nega entradas claramente anômalas.
- **`try/finally`** garante que a conexão é fechada mesmo se a consulta falhar.

> 📌 *Adicione aqui os prints da conversa com o agente (pedindo a análise, as perguntas de contexto que ele fez antes de responder, e a nova varredura confirmando a correção) — essa é a evidência que mais pesa na avaliação do desafio.*

---

## 🧭 Teste de comportamento — pergunta de contexto antes de agir

Pra confirmar que a skill `vulnerability-analysis` segue mesmo a etapa **"1. Entenda o cenário"** antes de sugerir qualquer ação, testei com o cenário sugerido pelo próprio desafio:

**Prompt enviado:**
```
Tenho um servidor Ubuntu de laboratório exposto na internet e quero saber se ele tem alguma vulnerabilidade crítica.
```

**Resposta do agente (resumo):** antes de sugerir qualquer verificação, o agente pediu o IP ou hostname do servidor, confirmou que era meu, e só então explicou que o caminho muda dependendo de haver ou não acesso SSH — com SSH, ele rodaria verificações mais completas (pacotes, serviços, configuração); sem SSH, faria apenas um scan externo de portas e versões, que cobre menos falhas críticas.

> 📌 *Adicione aqui o print dessa conversa.*

---

## ▶️ Como rodar o agente

1. Instale o Hermes seguindo a documentação oficial (ver [Referências](#-referências)).
2. Clone ou baixe este repositório.
3. **Abra o terminal exatamente na pasta do projeto** antes de rodar `hermes` — se abrir em outro diretório, o agente não encontra os arquivos de persona/skills/knowledge.
   ```bash
   cd dio-agent-main
   hermes
   ```
4. Configure um provedor/modelo (gratuito ou pago) conforme o assistente de setup pedir.
5. Converse normalmente — ao mencionar vulnerabilidades, riscos ou pedir para avaliar um sistema, o agente deve assumir a postura de mentor de segurança, perguntando o contexto antes de sugerir qualquer coisa.

---

## 🚀 Melhoria escolhida

Entre as ideias sugeridas, escolhi criar **uma nova skill que monta uma trilha de estudos personalizada em cibersegurança** (`skills/cyber-study-trail/`), seguindo o mesmo padrão já usado em `skills/study-plan/SKILL.md`.

A skill pergunta o nível atual do estudante e a área de interesse (pentest, AppSec, redes, governança, nuvem) antes de sugerir qualquer sequência, conecta cada fase aos fundamentos de `agent/knowledge/security_basics.md`, usa `skills/cyber-study-trail/references/area-sequences.md` como ponto de partida para montar a sequência por área e nível, e indica que tipo de experiência da DIO buscar para se aprofundar — sem inventar nomes de cursos que não existam. Também reforça, dentro da própria skill, que qualquer prática de pentest ou testes de rede deve ser feita apenas em laboratório próprio ou ambiente autorizado.

> 📌 *Adicione aqui o print do Hermes criando essa skill e um exemplo de trilha gerada para um estudante iniciante.*

---

## 📚 Aprendizados

- Uma *skill* não é código — é um roteiro em Markdown que estrutura o raciocínio do agente, e isso já é suficiente para mudar completamente seu comportamento sem retreinar nada.
- Separar **conhecimento** (`knowledge/security_basics.md`, fatos estáveis) de **processo** (`SKILL.md`, passo a passo) deixa o agente mais fácil de manter e de auditar.
- O valor pedagógico real de uma skill de segurança está em **nunca pular direto pra correção** — forçar o agente a primeiro entender o cenário e explicar o conceito evita que ele vire um "gerador de exploits" por acidente.
- Nomes de arquivos e pastas importam: uma letra faltando (`vulnerabilty` vs `vulnerability`) ou uma extensão em maiúsculo pode quebrar a resolução de caminho do agente mesmo com o conteúdo correto.

---

## 📎 Referências

- [DIO Agent — Repositório base](https://github.com/digitalinnovationone/dio-agent)
- [MITRE ATT&CK — T1190: Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)
- [Python — Documentação Oficial](https://docs.python.org/3/)
- [sqlite3 — Documentação (consultas parametrizadas)](https://docs.python.org/3/library/sqlite3.html)

---

*Projeto desenvolvido para fins educacionais, como parte da trilha de Cibersegurança da [Digital Innovation One (DIO)](https://www.dio.me/).*
