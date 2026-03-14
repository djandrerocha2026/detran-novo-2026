
import time, random
def consultar_veiculo(placa, renavam):
    time.sleep(random.uniform(1,2))
    debitos=[{"tipo":"IPVA","valor":350},{"tipo":"Multa","valor":120},{"tipo":"Licenciamento","valor":90}]
    total=sum(d["valor"] for d in debitos)
    return {"placa":placa,"renavam":renavam,"debitos":debitos,"total":total}
