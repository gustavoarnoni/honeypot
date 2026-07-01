import socket
import datetime
import threading
import json
import os
import time
from collections import Counter

BANNER_SSH = b"SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.6\r\n"

lock = threading.Lock()

# Estado compartilhado entre todas as threads
estado = {
    "total_conexoes": 0,
    "ips": [],
    "ultimo_ip": "",
    "ultima_atividade": ""
}

def logar(ip, evento, dados=""):
    horario = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    entrada = {
        "horario": horario,
        "ip": ip,
        "evento": evento,
        "dados": dados
    }
    
    with lock:
        # Atualiza o estado do dashboard
        if evento == "conexao":
            estado["total_conexoes"] += 1
            estado["ips"].append(ip)
        estado["ultimo_ip"] = ip
        estado["ultima_atividade"] = horario
        
        # Salva no JSON
        with open("honeypot.json", "a") as f:
            f.write(json.dumps(entrada) + "\n")

def dashboard():
    while True:
        os.system("clear")
        
        with lock:
            total = estado["total_conexoes"]
            ips = estado["ips"]
            ultimo_ip = estado["ultimo_ip"]
            ultima_atividade = estado["ultima_atividade"]
        
        # Conta os IPs mais frequentes
        top_ips = Counter(ips).most_common(5)
        
        print("🍯 Honeypot SSH — Dashboard")
        print("━" * 35)
        print(f"Total de conexões : {total}")
        print(f"IPs únicos        : {len(set(ips))}")
        print(f"Último IP         : {ultimo_ip or '—'}")
        print(f"Última atividade  : {ultima_atividade or '—'}")
        
        if top_ips:
            print("\n📋 Top IPs:")
            for ip, count in top_ips:
                print(f"  {ip} — {count} conexões")
        
        time.sleep(2)  # atualiza a cada 2 segundos

def handle_cliente(cliente, ip):
    try:
        cliente.send(BANNER_SSH)
        logar(ip, "conexao", "banner SSH enviado")
        
        while True:
            dados = cliente.recv(1024)
            if not dados:
                break
            
            texto = dados.decode("utf-8", errors="ignore").strip()
            if texto:
                logar(ip, "dados", texto)
        
    except:
        pass
    finally:
        cliente.close()
        logar(ip, "desconexao")

def iniciar_honeypot(porta=2222):
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind(("0.0.0.0", porta))
    servidor.listen(5)
    
    # Inicia o dashboard em thread separada
    t_dashboard = threading.Thread(target=dashboard)
    t_dashboard.daemon = True
    t_dashboard.start()
    
    while True:
        cliente, endereco = servidor.accept()
        t = threading.Thread(target=handle_cliente, args=(cliente, endereco[0]))
        t.daemon = True
        t.start()

iniciar_honeypot()