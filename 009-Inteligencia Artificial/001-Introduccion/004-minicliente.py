from openai import OpenAI

# Leer la clave desde archivo
with open("clave.txt", "r") as f:
    api_key = f.read().strip()

# Crear cliente
client = OpenAI(api_key=api_key)

# Hacer consulta
response = client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "user", "content": "¿Que es Blender 3d?"}
    ]
)

# Mostrar respuesta
print(response.choices[0].message.content)
