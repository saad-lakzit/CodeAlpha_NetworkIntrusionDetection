# CodeAlpha_NetworkIntrusionDetection

## 📌 Description du projet

Ce projet a été réalisé dans le cadre du stage **CodeAlpha - Cyber Security Internship**.
Il consiste à mettre en place un **système de détection d'intrusion réseau (NIDS)** basé sur **Suricata**, avec configuration de règles personnalisées, surveillance du trafic en temps réel, mécanisme de réponse automatique (blocage d'IP) et visualisation des alertes via **EveBox**.

## 🏗 Architecture du test

- **Machine cible (NIDS) :** Ubuntu — IP `192.168.48.134` (interface `ens33`)
- **Machine attaquante (test) :** Kali Linux — IP `192.168.48.130` (interface `eth0`)

## 🛠 Outils utilisés

- **Suricata** (v6.0.4) — Moteur IDS
- **Docker** — pour exécuter EveBox
- **EveBox** — Visualisation des alertes
- **Python 3** — Script de réponse automatique
- **iptables** — Blocage des IP malveillantes

---

## ⚙️ 1. Installation de Suricata

```bash
sudo apt update
sudo apt install suricata -y
suricata --build-info
```

## ⚙️ 2. Configuration de base

Édition du fichier `/etc/suricata/suricata.yaml` :

- Définition du réseau local :
```yaml
HOME_NET: "[192.168.48.0/24]"
```

- Définition de l'interface réseau à surveiller :
```yaml
af-packet:
  - interface: ens33
```

- Vérification des chemins des règles :
```yaml
default-rule-path: /etc/suricata/rules

rule-files:
  - local.rules
```

## 🔄 3. Mise à jour des règles

```bash
sudo suricata-update
```

## 📝 4. Règles personnalisées (local.rules)

Fichier : `/etc/suricata/rules/local.rules`

```
alert icmp any any -> $HOME_NET any (msg:"ICMP Ping détecté depuis Kali"; sid:1000001; rev:1;)
alert tcp any any -> $HOME_NET any (flags:S; msg:"Possible scan Nmap SYN détecté"; sid:1000002; rev:1;)
alert tcp any any -> $HOME_NET 22 (msg:"Tentative de connexion SSH détectée"; sid:1000003; rev:1;)
```

## ✅ 5. Validation de la configuration

```bash
sudo suricata -T -c /etc/suricata/suricata.yaml -i ens33
```

Résultat attendu : `configuration provided was successfully loaded`

## ▶️ 6. Lancement de Suricata (surveillance en temps réel)

```bash
sudo suricata -c /etc/suricata/suricata.yaml -i ens33 -D
```

Vérification :
```bash
ps aux | grep suricata
```

Surveillance des logs :
```bash
sudo tail -f /var/log/suricata/fast.log
```

## 🎯 7. Tests d'attaque (depuis Kali)

```bash
ping -c 5 192.168.48.134
sudo nmap -sS 192.168.48.134
ssh saad@192.168.48.134
```

➡️ Les alertes correspondantes (SID 1000001, 1000002, 1000003) apparaissent dans `fast.log` et `eve.json`.

## 🤖 8. Script de réponse automatique (auto_response.py)

Ce script Python lit `eve.json` en continu et bloque automatiquement (via `iptables`) toute IP source ayant généré une alerte.

```bash
sudo python3 auto_response.py
```

Vérification des IP bloquées :
```bash
sudo iptables -L INPUT -v -n
```

Réinitialisation après test :
```bash
sudo iptables -F INPUT
```

## 📊 9. Visualisation avec EveBox (via Docker)

```bash
sudo docker run -it --rm --name evebox \
  -p 5636:5636 \
  -v /var/log/suricata:/var/log/suricata:ro \
  jasonish/evebox:latest \
  evebox oneshot --host 0.0.0.0 --no-open /var/log/suricata/eve.json
```

Accès au dashboard :
```
http://192.168.48.134:5636
```

➡️ Le dashboard affiche toutes les alertes générées (ICMP, scan Nmap, SSH) avec graphiques et filtres.

---

## 📂 Structure du dépôt

```
CodeAlpha_NetworkIntrusionDetection/
├── README.md
├── local.rules
├── auto_response.py
└── screenshots/
    ├── ifconfig_ubuntu.png
    ├── ifconfig_kali.png
    ├── suricata_test_config.png
    ├── alerts_fast_log.png
    ├── auto_response_blocking.png
    └── evebox_dashboard.png
```

## ✅ Résultats

- ✔️ Suricata installé et configuré avec succès
- ✔️ Règles personnalisées créées et fonctionnelles
- ✔️ Détection en temps réel validée (ICMP, scan SYN, SSH)
- ✔️ Réponse automatique (blocage IP) implémentée et testée
- ✔️ Visualisation des alertes via EveBox

## 👤 Auteur

Projet réalisé par **Saad** dans le cadre du stage CodeAlpha — Cyber Security.

## 🔗 Liens

- LinkedIn : [Lien vers le post du projet]
- Vidéo de démonstration : [Lien vers la vidéo]
