from openai import OpenAI
client = OpenAI(
api_key="sk-ZZHRziO-GMaUnc3FwKFfoA",
base_url="https://api.artemox.com/v1"
)

response = client.chat.completions.create(
model="deepseek-flash",
messages=[{"role": "user", "content": "Hello world"}]
#,stream=True
#,timeout=600
)
print(response.choices[0].message.content)
