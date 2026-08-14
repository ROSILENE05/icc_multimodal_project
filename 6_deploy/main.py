from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import tensorflow as tf

app = FastAPI(title="ICC Multimodal API", version="1.0")

# Carregamento do modelo otimizado (O(1) no startup)
MODEL_PATH = "../5_models/weights/optimized_cnn1d_icc.tflite"
interpreter = tf.lite.Interpreter(model_path=MODEL_PATH)
interpreter.allocate_tensors()
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Contrato de dados (Esquema de entrada)
class SignalPayload(BaseModel):
    features: list[float]

@app.get("/health")
def health_check():
    return {"status": "online", "model": "optimized_cnn1d_icc.tflite"}

@app.post("/predict")
def predict_intention(payload: SignalPayload):
    try:
        # Validação do tamanho do vetor (126 features)
        if len(payload.features) != 126:
            raise HTTPException(status_code=400, detail="Vetor de features deve ter tamanho 126.")
        
        # Formatando para a entrada da CNN (1, 126, 1)
        input_data = np.array(payload.features, dtype=np.float32).reshape(1, 126, 1)
        
        # Inferência
        interpreter.set_tensor(input_details[0]['index'], input_data)
        interpreter.invoke()
        prediction = interpreter.get_tensor(output_details[0]['index'])[0][0]
        
        # Lógica de Decisão (Limiar)
        intention = "Movimento" if prediction > 0.5 else "Repouso"
        
        return {
            "prediction_score": float(prediction),
            "intention_decoded": intention
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
