import json

with open('myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)

print("Token de acceso:", ourjson['access_token'])
print("Tiempo restante:", ourjson['expires_in'])
