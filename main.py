import json
import os
from dotenv import load_dotenv
from groq import Groq

with open('logs.json', 'r') as file:
    data = json.load(file)

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_KEY"),
)

def analyze_logs_with_ai(data, model):
    chat_completion = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Tu es un analyste en cybersécurité. Ta tâche est d'analyser les logs Windows fournis et d'identifier tout comportement suspect. Distingue les faits des hypothèses, indique le niveau de risque et propose des recommandations pour améliorer la sécurité."
            },
            {
                "role": "user",
                "content": f"Analyse les logs Windows suivants : {json.dumps(data)}. Propose des recommandations, indique le niveau de risque et distingue et explique concrétement ce qu'on peut en déduire."
            }
        ]
    )
    return chat_completion.choices[0].message.content

## Compte le nombre d'échecs de connexion par adresse IP
def count_failed_logins_by_ip(data):
    failed_logins = {}
    for i in data:
        if i['event_id'] == 4625:
            ip_address = i['ip']
            if ip_address in failed_logins:
                failed_logins[ip_address] += 1
            else:
                failed_logins[ip_address] = 1
    return failed_logins

## Compte le nombre total d'échecs de connexion
def count_failed_logins(data):
    count = 0
    for i in data:
        if i['event_id'] == 4625:
            count += 1
    return count

dict_failed_logins = count_failed_logins_by_ip(data)

def detect_suspicious_ips(dict_failed_logins):
    suspicious_ips = []
    for ip, count in dict_failed_logins.items():
        if count >= 5:
            suspicious_ips.append(ip)
    return suspicious_ips

print("Nombre d'échecs de connexion : ", count_failed_logins(data))
print("Échecs de connexion par adresse IP : ", dict_failed_logins)
print("Adresses IP suspectes : ", detect_suspicious_ips(dict_failed_logins))