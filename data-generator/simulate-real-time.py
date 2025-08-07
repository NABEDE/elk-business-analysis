# Configuration for Real-time Data Simulator
import csv
import socket
import time
import json
import argparse
import os
import random

DEFAULT_DATA_PATH = './data/sales/sales_data.csv'
DEFAULT_HOST = 'localhost'
DEFAULT_PORT = 5044  # par défaut pour Logstash Beats/TCP

def stream_data(file_path, host, port, delay):
    if not os.path.isfile(file_path):
        print(f"❌ Fichier introuvable : {file_path}")
        return

    print(f"🚀 Connexion à Logstash : {host}:{port}")
    print(f"📤 Envoi des données depuis : {file_path} toutes les {delay}s")

    try:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.connect((host, port))

                for row in reader:
                    message = json.dumps(row)
                    sock.sendall(message.encode('utf-8') + b'\n')
                    print(f"✅ Envoyé : {row['order_id']}")
                    time.sleep(delay + random.uniform(0, 0.5))  # pour varier un peu le rythme

        print("🎯 Simulation terminée.")
    except ConnectionRefusedError:
        print(f"❌ Connexion refusée sur {host}:{port} — Logstash est-il lancé ?")
    except KeyboardInterrupt:
        print("\n⏹️ Simulation arrêtée par l'utilisateur.")
    except Exception as e:
        print(f"💥 Erreur : {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulateur de flux de ventes en temps réel")
    parser.add_argument("--file", type=str, default=DEFAULT_DATA_PATH, help="Chemin vers le fichier CSV")
    parser.add_argument("--host", type=str, default=DEFAULT_HOST, help="Hôte de destination (Logstash)")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Port de Logstash (TCP)")
    parser.add_argument("--delay", type=float, default=1.0, help="Délai entre les envois (en secondes)")

    args = parser.parse_args()
    stream_data(args.file, args.host, args.port, args.delay)
