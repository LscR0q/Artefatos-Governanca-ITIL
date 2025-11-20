import re

log_sucesso = "Operação concluida com sucesso.Status 200."
log_falha = "Falha na operação.Status 404"

padrao = r"Erro"

resultado = re.search(padrao,log_falha)

if resultado :
    print("Log : Falha detectada!")
else:
    print("Log : Sucesso detectado!")