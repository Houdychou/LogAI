import json
import os
from dotenv import load_dotenv

load_dotenv()

groq_key = os.getenv('GROQ_KEY')
print("GROQ_KEY:", groq_key)

with open('logs.json', 'r') as file:
    data = json.load(file)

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