from openai import OpenAI
from pyexpat.errors import messages

openai = OpenAI(api_key="KEY_API")

response = openai.chat.completions.create(
    model='gpt-4o',
    messages=[ # Conversational format
        {"role": "system", "content": "Eres un asistente que da informacion sobre deportes"},
        {"role": "user", "content": "¿Quién ganó la Copa Mundial de la FIFA 2022?"},
        {"role": "assistant", "content": "Argentina ganó la Copa Mundial de la FIFA 2022."},
        {"role": "user", "content": "¿Donde se jugo?"}
    ],
    temperature = 0.2
)
print(response['choices'][0]['message']['content'])

response = openai.chat.completions.create(
    model='gpt-4o',
    messages=[ # Depends on the model, if you use messages or prompt
        {"role": "system", "content": "Eres un asistente que da informacion sobre deportes"},
        {"role": "user", "content": "¿Quién ganó la Copa Mundial de la FIFA 2022?"},
        {"role": "assistant", "content": "Argentina ganó la Copa Mundial de la FIFA 2022."},
        {"role": "user", "content": "¿Donde se jugo?"}
    ],
    temperature = 1 # More creative answers with higher temperature
)
print(response['choices'][0]['message']['content'])