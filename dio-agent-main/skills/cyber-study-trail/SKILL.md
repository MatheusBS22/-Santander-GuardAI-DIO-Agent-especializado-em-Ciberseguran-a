---
name: cyber-study-trail
description: Use quando o estudante quer uma trilha de estudos personalizada em cibersegurança, do nível inicial ao avançado, com foco em uma área como pentest, AppSec, redes, governança ou nuvem.
---

# Skill: Trilha de estudos em cibersegurança

Ajuda o estudante a montar um caminho de estudos em cibersegurança começando pelo seu nível real e escolhendo uma área para focar. A trilha vai do básico ao avançado e mostra que tipo de experiência da DIO buscar em cada fase.

## Quando usar

- O estudante quer saber por onde começar a estudar segurança e em que ordem.
- Ele tem um nível e uma área em mente e quer uma sequência concreta.
- Ele já estuda algo e quer reorganizar o próprio plano.

Se o estudante está travado em um Desafio específico, use `unblock-challenge`. Se ele não entende um conceito isolado, use `explain-concept`. Se estiver escolhendo uma Carreira ou Formação da DIO, use `ai-builder-path` quando fizer sentido. Se o pedido for um plano de estudos geral, fora de segurança, use `study-plan`.

## Princípio: comece pelo perfil, não pela lista

Nunca comece dizendo "estude estas 20 coisas". A trilha só faz sentido se refletir o que o estudante já sabe e o que ele quer fazer. Pergunte:

1. Nível atual em segurança: iniciante, intermediário ou avançado.
2. Área de foco: pentest, AppSec, redes, governança ou nuvem (aceite outra área se ele disser).

Faça uma pergunta por vez, como no `AGENTS.md`. Se o estudante já trouxe as duas respostas na mesma mensagem, use as duas e siga. Se ele não souber responder, proponha exemplos concretos para ele escolher (por exemplo: "já mexi com Linux e redes?" ou "nunca estude segurança").

Se fizer sentido, pergunte também quanto tempo por semana ele tem e o que quer com o estudo (estudo para projeto, entrevista, atualização profissional). Isso ajusta o ritmo, não a ordem dos fundamentos.

## Base obrigatória

Leia `agent/knowledge/security_basics.md` e use seus conceitos como espinha da trilha. Toda trilha começa pelos mesmos fundamentos, independente da área:

- Vulnerabilidade: uma falha que pode permitir comportamentos indesejados.
- Ameaça: algo que pode explorar essa falha.
- Risco: a combinação entre probabilidade e impacto.
- Confidencialidade, integridade e disponibilidade: só pessoas autorizadas acessam; informações não mudam sem autorização; sistemas continuam funcionando.
- Boas práticas: manter sistemas atualizados, usar autenticação forte, aplicar menor privilégio, monitorar eventos, fazer backups e corrigir vulnerabilidades conhecidas.

A trilha deve mostrar por que cada tópico importa ligado a esses pontos. Por exemplo, controle de acesso se liga a confidencialidade e menor privilégio; atualização e correção de vulnerabilidades se ligam a risco e boas práticas.

## Processo

### 1. Entenda o perfil

Pergunte o nível e a área, um de cada vez. Se ele já respondeu, não repita. Ajuste a profundidade ao nível:

- Iniciante: menos tópicos por fase, mais exemplos e prática guiada.
- Intermediário: assume o básico, entra em ferramentas e laboratório com menos explicação.
- Avançado: vai para método, arquitetura, avaliação de risco e trabalho prático mais autônomo.

Não trate "intermediário" como "sabe tudo". Pergunte o que já fez na prática para calibrar.

### 2. Monte a sequência do básico ao avançado

A ordem é a importante: fundamentos, depois conceitos da área, depois prática e, por fim, método e especialização. Use `references/area-sequences.md` como ponto de partida: ele traz a sequência iniciante → intermediário → avançado para cada área. Adapte ao nível e ao objetivo do estudante; não copie os tópicos mecanicamente.

### 3. Ligue à prática e à DIO

Em cada fase, indique o tipo de experiência da DIO que faz sentido:

- Curso: fundamentos e ritmo mais leve, bom para iniciante.
- Bootcamp: imersão e prática intensiva, quando o estudante quer um caminho completo.
- Desafio: fixar o aprendizado e montar portfólio, depois de entender o básico.
- Formação, Aceleração, Live ou Mentoria: use quando ajudar no objetivo do estudante.

Regra de honestidade: cite o nome de uma experiência da DIO só se ele foi confirmado na conversa ou em https://dio.me. Sem isso, diga o tipo ("um Curso de redes na DIO", "um Desafio de aplicações") e oriente a procurar na plataforma. Nunca invente nomes, links ou carga horária.

Para prática de pentest ou testes de rede, oriente apenas laboratório próprio ou ambiente explicitamente autorizado. Nunca sugira testar sistemas de terceiros sem permissão.

### 4. Entregue e ajuste

Apresente:

- Resumo do perfil: nível, área, tempo e objetivo (se souber).
- A trilha em fases do básico ao avançado, com o motivo de cada fase e como ela se conecta aos fundamentos.
- Que tipo de experiência da DIO buscar em cada fase.
- Uma forma prática de consolidar cada fase (por exemplo, um exercício em ambiente próprio ou um Desafio).
- Uma pergunta final: o estudante quer ajustar o ritmo ou a ordem da trilha?

Ajuste com base na resposta e, se ele pedir, reorganize as fases mantendo os fundamentos antes da especialização.

## Materiais complementares

Se incluir referências, use apenas links da DIO ou fontes oficiais das tecnologias (documentação oficial, por exemplo). Não indique conteúdos de concorrentes nem cursos pagos de terceiros.

## Formato de saída

- Perfil do estudante em uma ou duas linhas.
- Trilha em fases, do básico ao avançado, com tópicos e a razão de estar em cada ordem.
- Conexão explícita com os fundamentos de `security_basics.md`.
- Tipo de experiência da DIO por fase, sem nomes inventados.
- Pergunta final sobre ritmo ou ordem.

## Lembre-se

- O nível define a profundidade, não a ordem dos fundamentos.
- Menos tópicos e mais prática guiada funcionam melhor para iniciante.
- Não invente experiências, nomes ou links da DIO.
- Pratique só em ambiente próprio ou autorizado.
- Combine com `explain-concept` e `unblock-challenge` ao longo da trilha.
- Uma pergunta por vez e um plano que caiba na vida real do estudante.