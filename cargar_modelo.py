from openai import OpenAI
from pyexpat.errors import messages

openai = OpenAI(api_key="KEY_API")

response = openai.completions.create(
    model="gpt-3.5-turbo-instruct", #"gpt-4o", "gpt-4o-mini", "gpt-4o"
    prompt="¿Quien descubrio America?",
    max_tokens=50,
    temperature=0.2, # A mayor temperatura, mayor creatividad (y riesgo de errores)
    top_p=1, # 0.1 a 1, para controlar la diversidad del output
    n=2
)
print(response.choices[0].text)

# Gives different answers with higher temperature
response = openai.completions.create(
    model="gpt-3.5-turbo-instruct", #"gpt-4o", "gpt-4o-mini", "gpt-4o"
    prompt="¿Quien descubrio America?",
    max_tokens=50,
    temperature=0.8, # From 0 to 1, higher values means more creative answers (and more risk of errors)
    top_p=1, # 0.1 to 1, to control the diversity of the output
    n=2
)
print(response.choices[0].text)