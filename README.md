# authguard-py

Detector de anomalias em registros de login, escrito em Python, com alertas pontuados por risco e resumo de incidente gerado com IA.

> 🚧 Projeto em desenvolvimento — construído em público, um passo de cada vez. Todos os dados usados são sintéticos.

## Objetivo

Analisar eventos de login e identificar comportamentos suspeitos, como um analista de SOC faria na triagem inicial de alertas de autenticação.

## Detecções planejadas

- [ ] Força bruta — muitas falhas de login do mesmo usuário/IP em janela curta
- [ ] Credential stuffing — um IP tentando muitos usuários diferentes
- [ ] Horário atípico — login fora do padrão histórico do usuário
- [ ] Dispositivo/IP novo — primeiro acesso de uma origem desconhecida
- [ ] Viagem impossível — logins em locais distantes em intervalo incompatível

## Como vai funcionar

1. Um gerador cria eventos de login sintéticos (usuários, IPs, dispositivos, horários, sucesso/falha).
2. As regras de detecção analisam os eventos e geram alertas com pontuação de risco.
3. Um relatório resume o incidente em linguagem natural — com IA quando houver chave de API, ou por template local sem ela.

## Stack

- Python 3.12
- pytest para testes
- GitHub Actions para integração contínua

## Roadmap

- [ ] Gerador de dados sintéticos e parser de eventos (CSV/JSON)
- [ ] Regras de detecção e pontuação de risco
- [ ] Relatório de incidente (Markdown/HTML) e resumo com IA
- [ ] Testes, exemplos e documentação
