# DIO Agent — Especialização em Cibersegurança

Projeto desenvolvido a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), com o objetivo de especializar o agente de IA em Segurança da Informação, principalmente na análise defensiva de vulnerabilidades.

A proposta é transformar o agente em um mentor de cibersegurança capaz de auxiliar na identificação de possíveis falhas, compreensão de riscos e orientação de medidas corretivas, sempre priorizando o aprendizado e a utilização de ambientes autorizados.

## Objetivos do projeto

- Especializar o agente em Segurança da Informação.
- Desenvolver uma habilidade específica para análise de vulnerabilidades.
- Ensinar conceitos de ameaças, riscos e a tríade CID.
- Avaliar impacto, probabilidade e severidade de possíveis vulnerabilidades.
- Orientar correções e boas práticas de segurança.
- Aplicar os conhecimentos em um laboratório controlado.

## Personalizações realizadas

O projeto original foi adaptado por meio de alterações nas instruções, na personalidade e na base de conhecimento do agente.

### Arquivos modificados

| Arquivo | Modificação |
|---|---|
| `AGENTS.md` | Integração da nova Skill na estrutura do agente e inclusão da base de conhecimento de segurança. |
| `agent/persona.md` | Ampliação da personalidade do agente para incluir orientações sobre Segurança da Informação. |

### Arquivos criados

| Arquivo | Finalidade |
|---|---|
| `agent/knowledge/security-basics.md` | Apresenta fundamentos de Segurança da Informação, vulnerabilidades, ameaças, riscos e tríade CID. |
| `skills/vulnerability-analysis/SKILL.md` | Define o processo de análise defensiva de vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Documenta a finalidade e o funcionamento da nova Skill. |

## Ferramentas utilizadas

- **Python:** desenvolvimento do laboratório para demonstração de vulnerabilidades.
- **SQLite:** banco de dados utilizado no cenário de testes, caso aplicável.
- **Hermes Agent:** ambiente utilizado para executar e interagir com o agente.
- **Git e GitHub:** versionamento e documentação do projeto.
- **Markdown:** criação das instruções e documentação.

## Configuração do ambiente — Hermes

Para executar o projeto, utilizei o Hermes como ambiente de execução do agente.

Documentação oficial: [Hermes Agent](https://hermes-agent.nousresearch.com/docs).

### Etapas gerais

1. Instalar o Hermes seguindo a documentação oficial.
2. Baixar ou clonar este repositório.
3. Abrir a pasta do projeto no Hermes.
4. Iniciar uma conversa com o agente.
5. Solicitar uma análise utilizando a Skill de análise de vulnerabilidades.

Repositório:

```bash
git clone https://github.com/Emanuelllegal/dio-agent-cybersecurity.git
```

> O Hermes funciona como o ambiente que permite ao agente acessar os arquivos e seguir as instruções do projeto.

## Laboratório prático — Análise de vulnerabilidade

Nesta etapa, será utilizado um arquivo Python (`app.py`) para simular uma aplicação de autenticação com uma possível vulnerabilidade de SQL Injection.

O objetivo é observar como o agente identifica a falha, explica os riscos envolvidos e orienta a implementação de uma correção.

### Cenário 1 — Código com possível vulnerabilidade

**Arquivo:** `lab/app.py`

[INSERIR AQUI O CÓDIGO DO LABORATÓRIO]

**Objetivo do teste:**
- Apresentar o código ao agente.
- Solicitar uma análise de segurança.
- Observar se o agente identifica a possível SQL Injection.
- Avaliar se ele explica o impacto e recomenda uma correção adequada.

**Evidência:**

[INSERIR PRINT DA ANÁLISE DO AGENTE]

### Cenário 2 — Código corrigido

Após a identificação da vulnerabilidade, será apresentada uma versão corrigida utilizando consultas parametrizadas.

**Objetivo do teste:**
- Apresentar a versão corrigida ao agente.
- Solicitar uma nova análise.
- Verificar se ele reconhece a mitigação da vulnerabilidade.
- Avaliar se as recomendações estão coerentes com a correção realizada.

**Evidência:**

[INSERIR PRINT DA ANÁLISE DO CÓDIGO CORRIGIDO]

## Resultados dos testes

Esta seção será preenchida após a execução dos testes no Hermes.

| Teste | Resultado |
|---|---|
| Identificação da possível SQL Injection | Pendente |
| Avaliação de impacto e risco | Pendente |
| Recomendação de correção | Pendente |
| Análise da versão corrigida | Pendente |

## Segurança e responsabilidade

Todos os testes devem ser realizados em arquivos próprios e ambientes de laboratório controlados.

O objetivo do projeto é estudar vulnerabilidades, compreender seus impactos e aprender a implementar medidas de proteção, sem direcionar atividades contra sistemas de terceiros.

## Referências

- [DIO Agent — Repositório original](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — Documentação oficial](https://hermes-agent.nousresearch.com/docs)
- [OWASP — Top 10](https://owasp.org/www-project-top-ten/)
- [Python — Documentação oficial](https://docs.python.org/3/)
- [SQLite — Documentação oficial](https://www.sqlite.org/docs.html)

---

**Projeto desenvolvido como parte do desafio prático da DIO — Bootcamp Santander Cibersegurança do Zero à Prática.**
