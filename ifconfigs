#!/bin/bash

# Demande à l'utilisateur l'adresse IP et le masque
read -p "Veuillez entrer l'adresse IP de base du réseau (ex: 192.168.1.0) : " base_ip
read -p "Veuillez entrer le masque de sous-réseau (ex: 255.255.255.0) : " subnet_mask

# Vérifie si l'adresse IP est valide
if [[ ! $base_ip =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    echo "Adresse IP invalide."
    exit 1
fi

# Conversion masque -> CIDR
cidr=$(echo $subnet_mask | awk -F. '{for(i=1;i<=4;i++) {while($i) {c+=($i%2); $i=int($i/2)}}} END {print c}')

# Récupère la partie réseau (3 premiers octets)
network_prefix=$(echo $base_ip | cut -d'.' -f1-3)

# Calcul du nombre d'hôtes
num_addresses=$((2**(32-cidr) - 2))

echo "Appareils connectés (scan réseau) :"
for i in $(seq 1 $num_addresses); do
    ip="$network_prefix.$i"
    if ping -c 1 -W 1 $ip &>/dev/null; then
        echo " - $ip est actif"
        arp -n $ip | grep -v incomplete
    fi
done

echo
echo "Interfaces réseau et IP :"
for interface in $(ls /sys/class/net/); do
    if [[ $interface != "lo" ]]; then
        ip_addr=$(ip -4 addr show $interface | grep "inet " | awk '{print $2}' | cut -d'/' -f1)
        if [[ -n $ip_addr ]]; then
            echo "$interface : $ip_addr"
        fi
    fi
done
