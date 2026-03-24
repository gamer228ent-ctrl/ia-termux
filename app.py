import requests

API_KEY = "TU_API_KEY_AQUI"

def preguntar(mensaje):
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": mensaje}]
    }

    try:
        r = requests.post(url, headers=headers, json=data, timeout=20)
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]

    except requests.exceptions.SSLError:
        return "❌ Error SSL (revisa red o certificados)"

    except Exception as e:
        return f"❌ Error: {e}"

