#!/bin/bash

# Fonction pour convertir masque -> CIDR
masque_vers_cidr() {
    echo $1 | awk -F. '{for(i=1;i<=4;i++){while($i){c+=($i%2); $i=int($i/2)}}} END{print c}'
}

# Fonction de scan
scan_reseau() {
    local base_ip=$1
    local cidr=$2
    local type=$3

    # Récupérer les 3 premiers octets
    network_prefix=$(echo $base_ip | cut -d'.' -f1-3)
    num_addresses=$((2**(32-cidr) - 2))

    echo "=== Appareils connectés en $type ==="
    for i in $(seq 1 $num_addresses); do
        ip="$network_prefix.$i"
        if ping -c 1 -W 1 $ip &>/dev/null; then
            echo " - $ip est actif"
            arp -n $ip | grep -v incomplete
        fi
    done
    echo
}

# Identifier interfaces Wi-Fi
wifi_iface=$(ls /sys/class/net/ | grep -E '^wl')
ethernet_iface=$(ls /sys/class/net/ | grep -E '^(en|eth)')

# Scan Wi-Fi
if [[ -n $wifi_iface ]]; then
    ip_wifi=$(ip -4 addr show $wifi_iface | grep "inet " | awk '{print $2}' | cut -d'/' -f1)
    mask_wifi=$(ip -4 addr show $wifi_iface | grep "inet " | awk '{print $2}' | cut -d'/' -f2)
    if [[ -n $ip_wifi ]]; then
        cidr_wifi=$mask_wifi
        scan_reseau "$ip_wifi" "$cidr_wifi" "Wi-Fi ($wifi_iface)"
    else
        echo "Aucune IP trouvée pour l'interface Wi-Fi ($wifi_iface)"
    fi
else
    echo "Aucune interface Wi-Fi détectée"
fi

# Scan Ethernet
if [[ -n $ethernet_iface ]]; then
    for iface in $ethernet_iface; do
        ip_eth=$(ip -4 addr show $iface | grep "inet " | awk '{print $2}' | cut -d'/' -f1)
        mask_eth=$(ip -4 addr show $iface | grep "inet " | awk '{print $2}' | cut -d'/' -f2)
        if [[ -n $ip_eth ]]; then
            scan_reseau "$ip_eth" "$mask_eth" "Ethernet ($iface)"
        else
            echo "Aucune IP trouvée pour l'interface Ethernet ($iface)"
        fi
    done
else
    echo "Aucune interface Ethernet détectée"
fi

