# Mise à jour du PDF avec les outils supplémentaires

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font("Arial", style='B', size=16)
pdf.cell(200, 10, "Guide Complet : Outils OSINT et Réseau", ln=True, align='C')

pdf.ln(10)
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "Introduction", ln=True)

pdf.set_font("Arial", size=10)
intro_text = """Ce guide présente une sélection d'outils permettant de collecter des informations sur 
une entité (personne, entreprise, adresse, etc.) ainsi que des outils réseau essentiels. Nous verrons comment les installer, les utiliser et 
exploiter leurs données pour obtenir un maximum d'informations."""
pdf.multi_cell(0, 5, intro_text)
pdf.ln(5)

# Outils pour la vie quotidienne
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "1. Outils pour la Vie Quotidienne", ln=True)
pdf.ln(5)

tools_life = [
    ("Google Dorks", "Affiner les recherches Google", "Trouver des fichiers cachés, emails, caméras en ligne"),
    ("Have I Been Pwned", "Vérifier si une adresse email a été compromise", "Liste des breaches associées à un email"),
    ("ExifTool", "Extraire les métadonnées des images", "Date, localisation GPS, modèle d'appareil photo"),
    ("Whitepages", "Obtenir des infos sur une personne aux USA", "Nom, adresse, numéro de téléphone"),
    ("TrueCaller", "Identifier les numéros de téléphone inconnus", "Nom et localisation d'un numéro"),
]

pdf.set_font("Arial", size=10)
for tool, usage, result in tools_life:
    pdf.cell(0, 7, f"{tool} - {usage}", ln=True, style="B")
    pdf.multi_cell(0, 5, f"Résultat attendu: {result}")
    pdf.ln(3)

# Outils pour la cybersécurité et réseau
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "2. Outils pour la Cybersécurité et Réseau", ln=True)
pdf.ln(5)

tools_cybersecurity = [
    ("Sherlock", "Trouver les comptes sociaux d'un pseudo", "Liste des réseaux sociaux"),
    ("Maltego", "Cartographier les connexions", "Graphique des relations"),
    ("theHarvester", "Récupérer emails et sous-domaines", "Liste des emails, sous-domaines, IPs"),
    ("FOCA", "Extraire les métadonnées", "Auteur du document, logiciels utilisés"),
    ("Recon-ng", "Automatiser la collecte OSINT", "Liste des hôtes, IPs, services"),
    ("SpiderFoot", "Scanner une cible", "Emails, leaks, technologies utilisées"),
    ("Metagoofil", "Extraire des documents d'un site", "Fichiers Word, PDF + métadonnées"),
    ("Shodan", "Scanner le web pour des serveurs", "Liste des IPs exposées et leurs services"),
    ("OSINT Framework", "Accéder à une base d'outils", "Ressources classées par type d'investigation"),
    ("Ping", "Tester la connectivité réseau", "Latence et état d’un hôte distant"),
    ("Nmap", "Scanner les ports et services", "Liste des ports ouverts et services actifs"),
    ("Netstat", "Lister les connexions réseau actives", "Affichage des connexions en cours"),
    ("Wireshark", "Analyser le trafic réseau", "Capture et inspection des paquets échangés"),
]

pdf.set_font("Arial", size=10)
for tool, usage, result in tools_cybersecurity:
    pdf.cell(0, 7, f"{tool} - {usage}", ln=True, style="B")
    pdf.multi_cell(0, 5, f"Résultat attendu: {result}")
    pdf.ln(3)

# Tableau récapitulatif
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "3. Tableau Récapitulatif", ln=True)
pdf.ln(5)
pdf.set_font("Arial", size=10)

table_data = tools_life + tools_cybersecurity
col_widths = [40, 70, 70]

for row in [["Outil", "Objectif", "Résultat"]] + table_data:
    for i, col in enumerate(row):
        pdf.cell(col_widths[i], 7, col, border=1)
    pdf.ln()

# Sauvegarde du fichier
pdf_path = "/mnt/data/Guide_Complet_OSINT_Reseau.pdf"
pdf.output(pdf_path, "F")

pdf_path
