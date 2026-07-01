# 🍯 SSH Honeypot

A fake SSH server that logs connection attempts in real time.

## Features

- Fake SSH banner (mimics a real server)
- Multithreaded (handles multiple attackers simultaneously)
- NDJSON logging (one JSON per line)
- Live terminal dashboard

## Usage

```bash
python3 honeypot.py
```

## Sample Output

```
🍯 Honeypot SSH — Dashboard
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total de conexões : 3
IPs únicos        : 1
Último IP         : 127.0.0.1
Última atividade  : 2026-07-01 19:44:58

📋 Top IPs:
  127.0.0.1 — 3 conexões
```

## Log Format (NDJSON)

Each line is a valid JSON object:

```json
{"horario": "2026-07-01 19:44:38", "ip": "127.0.0.1", "evento": "conexao", "dados": "banner SSH enviado"}
{"horario": "2026-07-01 19:44:43", "ip": "127.0.0.1", "evento": "dados", "dados": "gustavo"}
```

## Legal

Only run on networks and systems you own or have explicit permission to monitor.