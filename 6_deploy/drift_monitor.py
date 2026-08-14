import numpy as np
from scipy.stats import ks_2samp
import logging

# Configuração simples de log para FinOps/MLOps
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def check_data_drift(baseline_features, production_features, p_value_threshold=0.05):
    '''
    Compara duas distribuições de dados usando o teste de Kolmogorov-Smirnov.
    Retorna True se houver Data Drift detectado.
    '''
    drift_detected = False
    
    # Compara a distribuição da primeira feature (como proxy para o vetor inteiro em prol de O(1) loop)
    statistic, p_value = ks_2samp(baseline_features[:, 0], production_features[:, 0])
    
    if p_value < p_value_threshold:
        drift_detected = True
        logging.warning(f"DATA DRIFT DETECTADO! (p-value: {p_value:.4f}). Acionando pipeline de retreinamento (CT).")
    else:
        logging.info(f"Distribuição estável (p-value: {p_value:.4f}). Sem drift.")
        
    return drift_detected

if __name__ == "__main__":
    # Simulação rápida: Baseline vs Dados em Produção
    np.random.seed(42)
    # 1. Baseline (Distribuição normal)
    baseline = np.random.normal(0, 1, (1000, 126))
    
    # 2. Produção Normal (Semelhante ao baseline)
    prod_normal = np.random.normal(0, 1.1, (100, 126))
    logging.info("Checando lote de produção NORMAL...")
    check_data_drift(baseline, prod_normal)
    
    # 3. Produção com Drift (Sinal degradado por suor no eletrodo)
    prod_drifted = np.random.normal(0.5, 1.5, (100, 126))
    logging.info("Checando lote de produção COM DEGRADAÇÃO (Drift)...")
    check_data_drift(baseline, prod_drifted)
