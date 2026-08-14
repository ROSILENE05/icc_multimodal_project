# Interface Cérebro-Computador (ICC) Multimodal

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)]()
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)]()

## 🧠 Visão Geral
Este projeto apresenta uma arquitetura de alta performance para uma **Interface Cérebro-Computador (ICC) Multimodal**, capaz de decodificar intenções motoras humanas (EEG/EMG) em tempo real. Projetado com foco em **Edge AI**, a solução combina processamento de sinais de baixa latência com redes neurais profundas quantizadas para execução eficiente em dispositivos embarcados.

## 🚀 Destaques Arquiteturais
*   **Pipeline de Alta Performance:** Ingestão de dados em tempo real otimizada (C++/Rust/Python).
*   **Inteligência Híbrida:** Modelo 1D-CNN treinado para extração de características espaciais e temporais.
*   **Otimização Edge-AI:** Quantização Pós-Treinamento (TFLite) reduzindo latência de inferência para **< 0.2ms**.
*   **Monitoramento Ativo:** Sistema de detecção de *Data Drift* integrado para garantir precisão contínua.
*   **Infraestrutura Cloud-Native:** Conteinerização pronta para produção via Docker e orquestração K8s.

## 📂 Estrutura do Repositório
- `1_docs/`: Documentação completa de Arquitetura, OKRs e Pipeline de MLOps.
- `2_data/`: Datalake estruturado (Raw, Processed).
- `5_models/`: Pesos do modelo, artefatos de treinamento e binários otimizados (`.tflite`).
- `6_deploy/`: Código de produção (FastAPI, Dockerfile e Monitoramento de Drift).

## 🛠️ Tecnologias
- **Deep Learning:** TensorFlow / Keras (CNN-1D).
- **Processamento de Sinais:** SciPy, NumPy (Butterworth filters, PSD via Método de Welch).
- **Deploy:** FastAPI, Docker, Uvicorn.
- **Governança:** GitOps, TDD/BDD, MLOps (Drift Analytics).

## 📊 Métricas de Desempenho
| Métrica | Resultado |
| :--- | :--- |
| **Acurácia de Validação** | 96.00% |
| **Latência de Inferência (Média)** | 0.007 ms |
| **Footprint de Memória** | < 1MB |

## 🚀 Como Executar
1. Clone o repositório:
   `git clone https://github.com/ROSILENE05/icc_multimodal_project.git`
2. Construa o contêiner de produção:
   `docker build -t icc-multimodal .`
3. Execute o serviço:
   `docker run -p 8000:8000 icc-multimodal`

---
*Desenvolvido como uma solução de alta performance para neurotecnologia assistiva.*
