import json

with open('logs.json', 'r') as file:
    data = json.load(file)

count = 0

def count_failed_logins(data):
    count = 0
    for i in data:
        if i['event_id'] == 4625:
            count += 1
    return count

print("Nombre d'échecs de connexion : ", count_failed_logins(data))