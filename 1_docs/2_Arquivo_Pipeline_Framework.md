# Arquivo Pipeline e Framework MLOps
## Projeto: Interface Cérebro Computador (ICC) Multimodal

### 1. Governança e Data Lineage (Linhagem de Dados)
O ciclo de vida dos dados segue o padrão Medalhão (Medallion Architecture) adaptado para Edge AI:
*   **Camada Raw (Bruta):** Dados imutáveis captados pelos sensores C++/Rust. Formato: CSV/Parquet.
*   **Camada Processed (Prata):** Sinais filtrados (remoção de artefatos 50/60Hz e ruído muscular no EEG).
*   **Camada Curated (Ouro):** Matrizes de tensores formatadas para treinamento dos modelos (CNN/LSTM/Quantum).

### 2. Fluxo de Ingestão (Data Engineering)
*   **Origem:** Sensores multimodais (Hardware simulado).
*   **Taxa de Amostragem (Sampling Rate):** EEG (250Hz - 1000Hz), EMG (1000Hz).
*   **Estratégia de Buffer:** Buffers circulares com complexidade de escrita e leitura O(1) para evitar gargalos de memória RAM durante a coleta contínua.

### 3. Pipeline de MLOps (CI/CD/CT)
*   **Rastreamento de Experimentos:** Utilização de MLFlow para versionar hiperparâmetros (Learning Rate, arquitetura de rede, ansatz quântico).
*   **Continuous Training (CT):** Gatilhos baseados em Data Drift (se a distribuição dos sinais do paciente mudar significativamente, o modelo será retreinado).
