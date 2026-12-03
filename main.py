import json

with open('logs.json', 'r') as file:
    data = json.load(file)

count = 0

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

def count_failed_logins(data):
    count = 0
    for i in data:
        if i['event_id'] == 4625:
            count += 1
    return count

dict_failed_logins = count_failed_logins_by_ip(data)
print("Nombre d'échecs de connexion : ", count_failed_logins(data))
print("Échecs de connexion par adresse IP : ", dict_failed_logins)