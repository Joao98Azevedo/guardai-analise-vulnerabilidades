# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Especialização do **DIO Agent** (`digitalinnovationone/dio-agent`) configurada por meio de arquivos Markdown para atuar como um mentor defensivo de cibersegurança. Em vez de responder diretamente com comandos soltos ou códigos prontos sem avaliar o cenário, o agente esclarece o contexto, classifica riscos e orienta correções seguras com validação.

## Por que especializar o agente?

Nenhum modelo é treinado nessa especialização: o comportamento do agente vem das instruções estruturadas nos arquivos do projeto. Isso permite conduzir análises de segurança com critério defensivo, adaptadas ao ambiente (como laboratório, homologação ou produção), reduzindo recomendações genéricas e avaliando o risco antes de agir.

## Arquivos criados e alterados

- `skills/vulnerability-analysis/SKILL.md`: roteiro defensivo seguido pelo agente para entender o contexto, analisar a falha, mapear técnicas de segurança, avaliar risco e orientar correção e validação.
- `skills/vulnerability-analysis/README.md`: documentação da skill voltada para leitura humana.
- `agent/knowledge/security-basics.md`: base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade Confidencialidade, Integridade e Disponibilidade (CID) e boas práticas defensivas.
- `agent/persona.md`: ajuste de persona para postura defensiva, investigativa e educativa.
- `AGENTS.md`: registro da skill `vulnerability-analysis` na tabela de habilidades do agente.
- `app.py`: código de laboratório utilizado nos testes de vulnerabilidade e validação após correção.

## Como rodar o agente no harness

1. Baixe ou clone o repositório base (`digitalinnovationone/dio-agent`) e abra a pasta do projeto no terminal do **VS Code**.
2. Instale o **Hermes** conforme a documentação indicada no projeto base.
3. Execute o `hermes` **diretamente dentro da pasta raiz do projeto** (rodar fora da pasta faz com que ele não encontre os arquivos locais de `AGENTS.md`, `agent/` e `skills/`).
4. Interaja com o agente para testar a análise de código, a revalidação após correção e cenários de infraestrutura em ambiente de laboratório.

## Melhoria escolhida

Padronização da saída de avaliação de risco (**Impacto**, **Probabilidade** e **Severidade**) vinculada à tríade CID e à orientação de validação após correção, facilitando a comparação entre diferentes cenários analisados no laboratório.

## Aviso de uso em laboratório

Todos os testes e códigos deste projeto foram executados exclusivamente em ambiente de laboratório sob controle e autorização própria.
