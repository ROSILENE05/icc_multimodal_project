# Arquivo de Projeto e Etapas (Métricas e Kanban)
## Projeto: Interface Cérebro Computador (ICC) Multimodal

### 1. OKRs (Objectives and Key Results)
**Objetivo Principal:** Construir uma ICC preditiva, multimodal e em tempo real com hardware Edge-friendly.
*   **KR 1:** Atingir e manter precisão > 90% na decodificação de intenção motora (Baseline alcançou 96%).
*   **KR 2:** Reduzir a latência de inferência para menos de 5ms (Baseline otimizado alcançou média de 0.007ms).
*   **KR 3:** Manter o footprint (tamanho) do modelo em memória abaixo de 1MB.

### 2. KPIs (Key Performance Indicators) MLOps & FinOps
*   **Latência de API (p99):** Tempo de resposta do endpoint FastAPI.
*   **Data Drift Score (p-value):** Distância estatística entre os sinais de entrada atuais e os dados do Datalake.
*   **Custo Computacional de Borda:** Consumo de CPU/Bateria do dispositivo IoT durante 24 horas de uso contínuo.

### 3. Quadro Kanban (Resumo do Fluxo V-Gate)
| To Do (Backlog) | In Progress | Done (Concluído) |
| :--- | :--- | :--- |
| Testes E2E (Físicos) | Integração com Cadeira de Rodas | Fase 0: Arquitetura & Design |
| Refatoração de Warnings (Keras) | | Fase 1: Ingestão de Dados (Edge) |
| Coleta de EMG real | | Fase 2: Processamento PSD (O(N log N))|
| Implementação de Quantum ML | | Fase 3: Treinamento Modelo Baseline CNN |
| | | Fase 4: Otimização & Quantização TFLite |
| | | Fase 5: FastAPI & Dockerfile |
| | | Fase 6: Drift Analytics & OKRs |
