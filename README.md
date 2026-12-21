# DIO Agent — Especialização em Cibersegurança

## Sobre o projeto

Este projeto foi desenvolvido como parte do desafio de especialização do DIO Agent, com o objetivo de personalizar o agente para atuar como um assistente de estudos em Segurança da Informação e análise de vulnerabilidades.

A proposta foi ampliar os conhecimentos do agente, adicionar uma nova Skill e utilizar o Hermes Agent para analisar e corrigir um código Python vulnerável.

## Objetivos

- Personalizar o DIO Agent com conhecimentos de Segurança da Informação.
- Adicionar uma Skill voltada à análise de vulnerabilidades.
- Identificar falhas de segurança em aplicações Python.
- Utilizar o Hermes Agent como ferramenta de análise e correção.
- Documentar as vulnerabilidades encontradas e as melhorias aplicadas.

## Personalizações realizadas

Foram realizadas as seguintes alterações no projeto original:

| Arquivo | Modificação |
|---|---|
| `AGENTS.md` | Inclusão da nova Skill e da base de conhecimento em segurança. |
| `agent/persona.md` | Ampliação da persona para incluir conhecimentos de Segurança da Informação. |
| `agent/knowledge/security-basics.md` | Novo arquivo com fundamentos de segurança, ameaças, vulnerabilidades, riscos e boas práticas. |
| `skills/vulnerability-analysis/SKILL.md` | Criação de uma Skill para análise defensiva de vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Documentação da nova Skill. |

## Skill: Análise de Vulnerabilidades

A nova Skill foi criada para orientar o agente na análise defensiva de aplicações e sistemas.

Seu processo considera:

1. Verificar o contexto e a autorização para a análise.
2. Compreender o funcionamento da aplicação.
3. Identificar possíveis vulnerabilidades.
4. Avaliar os riscos encontrados.
5. Apresentar recomendações de correção.
6. Explicar os conceitos envolvidos de forma didática.

## Laboratório prático — SQL Injection

Nesta etapa, foi utilizado um exemplo em Python com SQLite para demonstrar uma vulnerabilidade de SQL Injection.

### Código original — `lab/app.py`

O código original realizava uma consulta SQL utilizando f-strings para inserir diretamente os valores informados pelo usuário.

Essa prática permite que entradas maliciosas alterem a estrutura da consulta SQL, podendo comprometer a autenticação e a segurança dos dados.

**Vulnerabilidades identificadas:**

- SQL Injection (CWE-89).
- Construção insegura de consultas SQL.
- Comparação direta de senhas, sem utilização de hash seguro.

### Análise e correção com Hermes Agent

O código foi analisado pelo Hermes Agent, que identificou a vulnerabilidade e apresentou uma versão corrigida, salva em `lab/app_modificado.py`.

**Principais correções realizadas:**

- **Consultas SQL parametrizadas:** substituição da interpolação por f-strings pelo uso de parâmetros (`?`), impedindo que entradas sejam interpretadas como parte do comando SQL.
- **Proteção de senhas:** implementação de hash utilizando PBKDF2 com SHA-256 e salt aleatório.
- **Comparação segura:** utilização de `hmac.compare_digest()` para verificar os hashes.
- **Validação de entradas:** verificação dos dados recebidos antes da autenticação.
- **Tratamento de erros:** falhas na consulta ao banco de dados resultam em acesso negado.

A versão corrigida também utiliza a coluna `password_hash` no banco de dados, sendo necessário que a estrutura da tabela e os registros estejam preparados para armazenar os hashes.

### Evidência da análise

A imagem abaixo registra a análise realizada pelo Hermes Agent, incluindo a identificação da vulnerabilidade e as recomendações de correção.

![Análise de SQL Injection realizada pelo Hermes Agent](lab/analise-sql-injection-hermes.png)

### Estrutura do laboratório

```text
lab/
├── app.py
├── app_modificado.py
└── analise-sql-injection-hermes.png
```

## Ferramentas e tecnologias

- Python
- SQLite
- Hermes Agent
- DIO Agent
- Git e GitHub
- Markdown

## Aprendizados

Durante o desenvolvimento, foi possível compreender melhor como vulnerabilidades podem surgir em aplicações simples e como práticas seguras de programação ajudam a reduzir riscos.

O laboratório permitiu estudar SQL Injection, consultas parametrizadas, armazenamento seguro de senhas e o uso de agentes de IA como apoio à análise de código e à identificação de problemas de segurança.

## Referências

- [DIO Agent — Digital Innovation One](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — Documentação](https://hermes-agent.nousresearch.com/docs)
- [OWASP — SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
- [CWE-89 — Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89.html)
- [Python — Documentação oficial](https://docs.python.org/3/)
- [SQLite — Documentação oficial](https://www.sqlite.org/docs.html)

---

**Projeto desenvolvido para o desafio de especialização do DIO Agent — Segurança da Informação.**
