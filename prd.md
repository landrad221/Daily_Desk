# PRD — Sistema de Controle de Mensageria Condominial

**Versão:** 1.0  
**Escopo:** MVP  
**Tipo de documento:** Product Requirements Document

## 1. Visão geral do produto

### 1.1. Objetivo

Desenvolver um sistema informatizado para gerenciamento e controle da mensageria condominial, permitindo registrar, acompanhar e consultar as movimentações de recebimento e entrega da mensageria entre os responsáveis pelo serviço.

O sistema deverá centralizar as informações operacionais, reduzir atividades manuais, evitar duplicidade de registros e proporcionar maior rastreabilidade sobre as condições e responsabilidades relacionadas à mensageria.

### 1.2. Problema que o produto pretende resolver

Atualmente, o controle da mensageria depende de processos manuais e registros distribuídos entre diferentes responsáveis e ferramentas. Essa situação dificulta:

- A conferência das encomendas recebidas.
- A identificação de divergências entre volumes informados e efetivamente entregues.
- O acompanhamento das movimentações da mensageria.
- A identificação dos responsáveis por cada transferência.
- A consulta de registros anteriores.
- A manutenção de um histórico confiável das ocorrências.

### 1.3. Público-alvo

| Usuário | Responsabilidade |
|---|---|
| Mensageira | Recebimento, armazenamento, controle e entrega de encomendas. |
| Porteiros | Recebimento e controle da mensageria durante a ausência da mensageira. |

Ambos deverão conseguir registrar as movimentações da mensageria de acordo com suas responsabilidades operacionais.

## 2. Contextualização e identificação dos problemas

### 2.1. Rotina operacional

A mensageira trabalha nos seguintes horários:

- **Segunda a sexta-feira:** 09h00 às 18h00.
- **Sábados:** 09h00 às 14h00.

Durante sua ausência, a mensageria permanece sob responsabilidade dos porteiros. Ambos desempenham atividades relacionadas ao recebimento, protocolo, armazenamento e entrega de encomendas aos respectivos moradores.

### 2.2. Problemas identificados

#### P01 — Divergência na quantidade de encomendas

Entregadores podem informar uma quantidade total de volumes superior à quantidade efetivamente entregue ao condomínio. Em determinadas situações, não existe identificação clara dos volumes pendentes, dificultando a conferência e a identificação de possíveis divergências.

#### P02 — Falta de rastreabilidade

Não existe um processo centralizado que permita identificar com facilidade:

- Quem realizou a entrega da mensageria.
- Quem recebeu a mensageria.
- Quando ocorreu a movimentação.
- Em quais condições a mensageria foi transferida.
- Quais observações foram registradas durante a transferência.

#### P03 — Duplicidade de registros

A mensageira precisa preencher manualmente informações que já são registradas em outros aplicativos e processos, incluindo:

- Nome do entregador.
- Horário de recebimento.
- Quantidade de encomendas.
- Apartamentos e torres de destino.
- Loja ou plataforma de comércio eletrônico.

#### P04 — Dificuldade de consulta

A ausência de um histórico centralizado dificulta a recuperação de informações sobre movimentações anteriores e ocorrências operacionais.

### 2.3. Oportunidade

Criar uma solução simples e centralizada para registrar a transferência de responsabilidade da mensageria entre mensageira e porteiros, permitindo documentar as condições de recebimento e entrega e consultar o histórico das movimentações.

## 3. Objetivos e resultados esperados

### 3.1. Objetivos principais

1. Centralizar os registros de movimentação da mensageria.
2. Reduzir o preenchimento manual e a duplicidade de informações.
3. Registrar a responsabilidade pela mensageria em cada transferência.
4. Permitir o registro das condições físicas e operacionais da mensageria.
5. Facilitar a identificação de divergências e ocorrências.
6. Disponibilizar histórico consultável e relatórios exportáveis.

### 3.2. Indicadores de sucesso

| Indicador | Resultado esperado |
|---|---|
| Registros centralizados | 100% das transferências registradas no sistema. |
| Identificação de responsáveis | Toda movimentação possui responsáveis identificados. |
| Rastreabilidade | Todas as movimentações possuem data e horário. |
| Consulta histórica | Registros anteriores disponíveis para consulta. |
| Duplicidade operacional | Redução do preenchimento repetido de informações. |

## 4. Escopo do produto

### 4.1. Escopo do MVP

O produto inicial será composto por quatro telas principais:

1. **Painel principal:** visão geral da mensageria e acesso às operações.
2. **Recebimento da mensageria:** registro de entrada e transferência de responsabilidade.
3. **Entrega da mensageria:** registro de saída e transferência de responsabilidade.
4. **Histórico e relatórios:** consulta, filtragem, exportação e impressão.

### 4.2. Fora do escopo inicial

Não fazem parte da primeira versão, salvo decisão posterior:

- Controle individual de encomendas.
- Integração automática com aplicativos de transportadoras.
- Comunicação automática com moradores.
- Rastreamento de entregadores.
- Gestão financeira ou cobrança de encomendas.
- Controle de estoque de encomendas.

Essas funcionalidades poderão ser consideradas em versões futuras.

## 5. Requisitos funcionais

### RF01 — Painel principal

O sistema deverá disponibilizar uma tela inicial contendo:

| ID | Requisito |
|---|---|
| RF01.1 | Exibir a data atual. |
| RF01.2 | Exibir o último registro realizado. |
| RF01.3 | Apresentar a situação atual da mensageria. |
| RF01.4 | Disponibilizar acesso rápido ao registro de recebimento. |
| RF01.5 | Disponibilizar acesso rápido ao registro de entrega. |
| RF01.6 | Apresentar o histórico recente de movimentações. |

**Comportamento esperado:** o painel deverá permitir que o usuário identifique rapidamente quem está responsável pela mensageria e quando ocorreu a última movimentação.

### RF02 — Recebimento da mensageria

O sistema deverá permitir registrar o recebimento da mensageria por um responsável.

| ID | Requisito |
|---|---|
| RF02.1 | Registrar automaticamente a data e o horário do recebimento. |
| RF02.2 | Identificar o responsável que está recebendo a mensageria. |
| RF02.3 | Identificar o responsável que está entregando a mensageria. |
| RF02.4 | Permitir registrar as condições da mensageria. |
| RF02.5 | Permitir adicionar observações. |
| RF02.6 | Solicitar confirmação antes de concluir o registro. |
| RF02.7 | Salvar o registro no histórico. |

**Comportamento esperado:** após a confirmação, o sistema deverá registrar a transferência de responsabilidade e atualizar a situação atual da mensageria.

### RF03 — Entrega da mensageria

O sistema deverá permitir registrar a entrega da mensageria a outro responsável.

| ID | Requisito |
|---|---|
| RF03.1 | Registrar automaticamente a data e o horário da entrega. |
| RF03.2 | Identificar o responsável que está entregando a mensageria. |
| RF03.3 | Identificar o responsável que está recebendo a mensageria. |
| RF03.4 | Permitir registrar observações sobre a entrega. |
| RF03.5 | Solicitar confirmação antes de concluir o registro. |
| RF03.6 | Salvar a movimentação no histórico. |
| RF03.7 | Atualizar a situação atual da mensageria. |

**Comportamento esperado:** após a confirmação, o sistema deverá registrar a transferência de responsabilidade e atualizar o responsável atual.

### RF04 — Histórico e relatórios

O sistema deverá disponibilizar uma área para consulta das movimentações realizadas.

| ID | Requisito |
|---|---|
| RF04.1 | Exibir registros anteriores. |
| RF04.2 | Permitir filtrar registros por data. |
| RF04.3 | Exibir os responsáveis envolvidos em cada movimentação. |
| RF04.4 | Exibir horários de recebimento e entrega. |
| RF04.5 | Disponibilizar observações registradas. |
| RF04.6 | Permitir exportar os registros. |
| RF04.7 | Permitir imprimir os registros. |

**Comportamento esperado:** o usuário deverá conseguir consultar movimentações anteriores e gerar documentos contendo os registros selecionados.

## 6. Regras de negócio

As regras abaixo estabelecem o comportamento esperado do sistema independentemente da interface utilizada.

| ID | Regra |
|---|---|
| RN01 | Toda movimentação deverá possuir data e horário registrados automaticamente. |
| RN02 | Toda movimentação deverá identificar o responsável que entrega e o responsável que recebe. |
| RN03 | A mensageria deverá possuir apenas um responsável atual por vez. |
| RN04 | Uma transferência somente poderá ser concluída após confirmação do usuário. |
| RN05 | Toda transferência concluída deverá ser armazenada no histórico. |
| RN06 | Registros históricos deverão preservar as informações originais da movimentação. |
| RN07 | O sistema deverá permitir registrar observações sobre as condições da mensageria. |
| RN08 | A situação atual deverá ser atualizada após cada transferência confirmada. |
| RN09 | O sistema deverá impedir transferências quando não houver um responsável atual identificado. |

### 6.1. Estados da mensageria

O sistema deverá trabalhar com estados que representem a responsabilidade atual pela mensageria:

- **Sob responsabilidade dos porteiros:** estado inicial ou durante a ausência da mensageira.
- **Sob responsabilidade da mensageira:** após o recebimento confirmado.
- **Sob responsabilidade dos porteiros:** após a entrega confirmada.

Cada mudança de estado deverá corresponder a uma movimentação registrada no histórico.

## 7. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF01 | A interface deverá ser simples e intuitiva. |
| RNF02 | O sistema deverá apresentar textos e controles de fácil compreensão. |
| RNF03 | As operações deverão fornecer confirmação visual de sucesso ou erro. |
| RNF04 | Os dados deverão ser armazenados de maneira persistente. |
| RNF05 | O sistema deverá preservar a integridade dos registros históricos. |
| RNF06 | O acesso às funcionalidades deverá ser adequado ao perfil operacional dos usuários. |
| RNF07 | O sistema deverá apresentar bom desempenho em computadores utilizados na administração do condomínio. |
| RNF08 | A interface deverá adaptar-se às resoluções de tela suportadas pela aplicação. |

## 8. Critérios de aceitação

### CA01 — Visualização do painel

- O usuário acessa o sistema.
- O sistema apresenta a data atual.
- O sistema apresenta o responsável atual pela mensageria.
- O sistema apresenta a última movimentação realizada.

### CA02 — Registro de recebimento

- O usuário acessa a tela de recebimento.
- Informa os responsáveis envolvidos.
- Registra as condições e observações.
- Confirma a operação.
- O sistema salva a movimentação e atualiza a situação da mensageria.

### CA03 — Registro de entrega

- O usuário acessa a tela de entrega.
- Informa os responsáveis envolvidos.
- Adiciona observações, quando necessário.
- Confirma a operação.
- O sistema salva a movimentação e atualiza o responsável atual.

### CA04 — Consulta histórica

- O usuário acessa o histórico.
- Seleciona um período.
- O sistema apresenta os registros correspondentes.
- O usuário consegue visualizar as observações e os responsáveis envolvidos.

### CA05 — Exportação e impressão

- O usuário seleciona os registros desejados.
- Solicita exportação ou impressão.
- O sistema gera uma representação dos dados selecionados.

## 9. Estrutura de dados conceitual

Para atender aos requisitos, o sistema deverá trabalhar inicialmente com as seguintes entidades:

| Entidade | Principais atributos |
|---|---|
| Usuário | ID, nome, identificação, situação. |
| Movimentação | ID, tipo, data, horário, responsável de origem, responsável de destino, observações. |
| Condição da mensageria | ID, movimentação, descrição, situação identificada. |
| Estado atual | Responsável atual, última movimentação, data da atualização. |

A estrutura poderá ser adaptada conforme a tecnologia escolhida para implementação.

## 10. Fluxo operacional principal

```mermaid
flowchart TD
    A([Início]) --> B[Painel principal]
    B --> C{Operação desejada}
    C -->|Receber| D[Registrar recebimento]
    C -->|Entregar| E[Registrar entrega]
    C -->|Consultar| F[Histórico e relatórios]
    D --> G[Informar responsáveis e condições]
    E --> H[Informar responsáveis e observações]
    G --> I{Confirmar operação?}
    H --> I
    I -->|Não| B
    I -->|Sim| J[Salvar movimentação]
    J --> K[Atualizar responsável atual]
    K --> B
    F --> L[Filtrar e consultar registros]
    L --> M[Exportar ou imprimir]
    M --> B
```

## 11. Evoluções futuras

Após a implementação e validação do MVP, poderão ser avaliadas as seguintes funcionalidades:

- Registro individual de encomendas.
- Conferência de volumes recebidos por entregador.
- Registro de quantidade informada versus quantidade efetivamente recebida.
- Identificação de encomendas pendentes.
- Associação de encomendas a apartamentos e torres.
- Registro de loja ou plataforma de origem.
- Anexação de fotografias como evidência de divergências.
- Geração de relatórios de ocorrências.
- Histórico individual de cada responsável.

Essas funcionalidades são especialmente relevantes para solucionar o problema original de divergência na entrega de múltiplos volumes, que não é completamente resolvido apenas pelo registro de transferência da mensageria.

## 12. Decisões pendentes

Antes do desenvolvimento, algumas definições precisam ser estabelecidas:

1. **Responsáveis:** os porteiros serão cadastrados individualmente ou o sistema identificará apenas o posto de portaria?
2. **Condições da mensageria:** será utilizada uma lista padronizada de condições (por exemplo, organizada, desorganizada, com pendências) ou um campo de observações livre?
3. **Confirmação:** será suficiente a confirmação de um único usuário ou ambos os responsáveis deverão confirmar a transferência?
4. **Autenticação:** cada funcionário terá usuário e senha próprios?
5. **Armazenamento:** o sistema será local, instalado em um computador da portaria, ou acessível pela rede?
6. **Exportação:** quais formatos serão necessários: PDF, CSV ou XLSX?

## 13. Definição final

O produto é um sistema de controle de movimentação e responsabilidade da mensageria condominial, com quatro telas principais, registro estruturado de transferências, histórico auditável e geração de relatórios.

O controle de responsabilidade pela mensageria deve ser separado do controle individual de encomendas. O primeiro pertence ao MVP descrito; o segundo poderá ser desenvolvido como módulo complementar, atendendo diretamente ao problema de divergência de volumes.
