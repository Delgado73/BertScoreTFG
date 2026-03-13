import json
from evaluador import EvaluadorBERTScore


#with open("/Users/delgado/PycharmProjects/PythonProject/preguntas25tfgsBERTSCORE.json", "r", encoding="utf-8") as f:
with open("/Users/delgado/PycharmProjects/PythonProject/preguntas100tfgsBERTSCORE.json", "r", encoding="utf-8") as f:

    datos = json.load(f)

preguntas = [d["pregunta"] for d in datos]
respuestas_reales = [d["respuesta_real"] for d in datos]

def extraer_respuesta_generada(d):
    if "respuesta_generada" in d:
        return d["respuesta_generada"]

    # Por si hubiera alguna sin campo de respuesta
    return ""

respuestas_generadas = [extraer_respuesta_generada(d) for d in datos]

evaluador = EvaluadorBERTScore()

print("Evaluando respuestas...\n")

resultado = evaluador.evaluar(respuestas_generadas, respuestas_reales)

resultados_df = resultado["df"]
medias = resultado["medias"]

resultados_df.insert(0, "pregunta", preguntas)

print("Resultados por pregunta:\n")
print(resultados_df)

print("\nMedias globales:")
for k, v in medias.items():
    print(f"{k}: {v:.4f}")
