import socket
import platform
import subprocess

def detect_os(target_ip):
    """
    Détecte le système d'exploitation d'un appareil sur le réseau.
    """
    try:
        # Tentative de connexion avec une socket pour vérifier l'existence de l'appareil
        socket.setdefaulttimeout(2)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((target_ip, 80)) # Port 80 pour le HTTP, peut être modifié
        s.close()

        # Utilisation de Nmap pour le fingerprinting (si Nmap est installé)
        try:
            result = subprocess.check_output(['nmap', '-O', target_ip]).decode('utf-8')
            if "OS:" in result:
                os_info = result.split("OS:")[1].split("\n")[0].strip()
                return f"OS détecté (Nmap): {os_info}"
        except FileNotFoundError:
            print("Nmap non trouvé, utilisation de platform.system() comme alternative.")
        except subprocess.CalledProcessError:
            print(f"Erreur lors de l'exécution de Nmap sur {target_ip}.")

        # Utilisation de la fonction platform.system() comme fallback
        return f"OS détecté (platform.system()): {platform.system()}"


    except (socket.timeout, ConnectionRefusedError):
        return "Appareil non joignable ou firewall bloquant."

    except Exception as e:
        return f"Erreur lors de la détection : {e}"


def scan_network(network_range):
    """
    Scanne un réseau pour détecter les appareils et leurs systèmes d'exploitation.
    """
    for i in range(1, 255):
        target_ip = f"{network_range}.{i}"
        os_info = detect_os(target_ip)
        print(f"Appareil {target_ip}: {os_info}")


if __name__ == "__main__":
    # Remplacez par la plage d'IP de votre réseau
    network_range = "192.168.1.0"
    scan_network(network_range)