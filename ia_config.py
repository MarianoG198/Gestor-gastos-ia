import os
import requests
from dotenv import load_dotenv

load_dotenv()

def clasificar_con_diccionario(descripcion):
    desc = descripcion.lower()
    categorias_map = {
        "Comida": ["supermercado", "hamburguesa", "pizza", "almuerzo", "cena", "helado", "chino", "carne", "restaurante", "comida", "mc", "burger"],
        "Transporte": ["nafta", "combustible", "sube", "uber", "taxi", "colectivo", "tren", "peaje", "nafta"],
        "Salud": ["farmacia", "medico", "remedio", "dentista", "clinica", "hospital"],
        "Ocio": ["cine", "netflix", "spotify", "cerveza", "bar", "boliche", "teatro", "entrada", "helado"],
        "Hogar": ["luz", "agua", "internet", "alquiler", "limpieza", "mueble", "gas", "expensas"],
        "Educacion": ["curso", "libro", "facultad", "colegio", "cuota", "utiles", "udemy"]
    }
    
    for categoria, palabras in categorias_map.items():
        if any(p in desc for p in palabras):
            return categoria
    return "Otros"

def clasificar_gasto(descripcion):
    api_url = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
    headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}
    
    # Prompt más robusto
    prompt = f"Categorize this expense into only one word: Comida, Transporte, Salud, Ocio, Hogar, Educacion. Expense: '{descripcion}'. Category:"

    try:
        # Aumentamos a 15 segundos para dar tiempo al servidor gratuito
        response = requests.post(api_url, headers=headers, json={"inputs": prompt}, timeout=15)
        
        if response.status_code == 200:
            resultado = response.json()
            # 🕵️ Debug: Vemos qué respondió la IA exactamente
            texto_ia = resultado[0]['generated_text'].split("Category:")[-1].strip().split()[0]
            print(f"DEBUG - IA respondió: {texto_ia}")
            
            categoria = texto_ia.replace(".", "").replace(",", "").capitalize()
            validas = ["Comida", "Transporte", "Salud", "Ocio", "Hogar", "Educacion"]
            
            if categoria in validas:
                return categoria

        raise Exception(f"Status {response.status_code} o respuesta inválida")

    except Exception as e:
        print(f"⚠️ IA fallback activado: {e}")
        return clasificar_con_diccionario(descripcion)