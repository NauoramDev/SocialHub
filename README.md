# SocialHub

Une application desktop minimaliste permettant d'accéder rapidement à vos applications web préférées (réseaux sociaux, plateformes éducatives, outils en ligne) directement depuis une petite fenêtre flottante positionnée en bas à droite de votre écran.

## 📋 Fonctionnalités

- **Accès rapide** : Fenêtre compacte (300x200px) toujours disponible en bas à droite de l'écran
- **Raccourcis personnalisables** : Sélectionnez jusqu'à 6 applications favorites parmi une liste pré-configurée
- **Navigateur intégré** : Ouverture des applications web directement dans une fenêtre dédiée
- **Persistance des cookies** : Mémorisation automatique des sessions (cookies et cache persistants)
- **Interface intuitive** : Navigation simple avec boutons "précédent", "suivant" et "rafraîchir"
- **Gestion des applications** : Ajout, suppression et organisation facile des raccourcis

## 🚀 Démarrage rapide

### Prérequis

- Python 3.8 ou supérieur
- Dépendances listées dans `requirement.txt`

### Installation

1. **Cloner le projet**
   ```bash
   git clone <votre-repo>
   cd SocialHub
   ```

2. **Créer un environnement virtuel** (recommandé)
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Sur Windows
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirement.txt
   ```

### Lancement

```bash
python App/main.pyw
```

L'application se lancera automatiquement avec une petite fenêtre en bas à droite de votre écran.

## 📦 Dépendances principales

- **customtkinter** (≥5.2.2) - Framework GUI moderne pour Python
- **PyQt6** / **PyQt6-WebEngine** - Moteur de rendu web intégré
- **pyautogui** - Détection et contrôle de la position de l'écran

## 📁 Structure du projet

```
SocialHub/
├── App/
│   ├── main.pyw              # Point d'entrée (application principale)
│   ├── selectedApp.py        # Fenêtre de sélection des raccourcis
│   └── browser.py            # Classe navigateur web intégré
├── ressources/
│   ├── social_networks.json  # Configuration des applications/raccourcis
│   └── icons/                # Icônes de l'application
├── main.spec                 # Configuration PyInstaller
├── requirement.txt           # Dépendances Python
└── README.md                 # Ce fichier
```

## 🎨 Utilisation

### Fenêtre principale

La fenêtre principale affiche jusqu'à **6 boutons** (2 colonnes × 3 lignes) correspondant à vos raccourcis sélectionnés.

- **Bouton "Change"** : Accédez à la fenêtre de sélection des raccourcis
- **Cliquer sur un raccourci** : Ouvre l'application web associée dans le navigateur intégré

### Fenêtre de sélection des raccourcis

Permet de cocher/décocher les applications que vous souhaitez avoir en raccourci. Maximum 6 applications sélectionnées.

### Navigateur intégré

Une fois une application ouverte :
- **←** Revenir à la page précédente
- **→** Aller à la page suivante
- **⟳** Rafraîchir la page
- Les **cookies et sessions** sont automatiquement conservés entre les redémarrages

## ⚙️ Configuration

### Ajouter/modifier des applications

Modifiez le fichier `ressources/social_networks.json` :

```json
{
    "NomApp": [
        "https://url-de-l-application.com",
        1
    ]
}
```

- **Clé** : Nom affiché du raccourci
- **URL** : Adresse web de l'application
- **Statut** : `1` = activé par défaut, `0` = désactivé

### Applications pré-configurées

| Application | URL | État |
|---|---|---|
| Instagram | `instagram.com` | ✅ |
| NumWorks | Calculette web | ✅ |
| Moodle INSA | Plateforme éducative | ✅ |
| INSA-Utils | Outils INSA | ✅ |
| Dossier étudiant INSA | MDW | ✅ |
| Mes Services Étudiant | MSE | ✅ |
| WhatsApp | `web.whatsapp.com` | ❌ |
| ChatGPT | `chatgpt.com` | ❌ |
| Discord | `discord.com` | ❌ |
| YouTube | `youtube.com` | ❌ |
| Twitch | `twitch.tv` | ❌ |
| X (Twitter) | `x.com` | ❌ |

## 🔨 Build / Compilation

Le projet utilise **PyInstaller** pour générer un exécutable Windows autonome.

### Générer l'exécutable

```bash
pyinstaller main.spec
```

L'exécutable `SocialHub.exe` sera créé dans le dossier `dist/`.

## 🌟 Points clés du code

### Architecture

- **MyApp** : Classe principale (CustomTkinter) - gère la fenêtre principale et les raccourcis
- **SelectedApp** : Fenêtre de sélection des applications (CustomTkinter)
- **Browser_Socialhub** : Navigateur web intégré (PyQt6)

### Positionnement intelligent

L'application détecte automatiquement la résolution de votre écran et se positionne en bas à droite pour une accessibilité maximale sans gêner votre workflow.

## 📝 Notes

- La fenêtre est **verrouillée en position** pour éviter les déplacements accidentels
- Les données utilisateur (cookies, cache) sont stockées dans `~/.socialhub_browser_data`
- L'interface est **responsive** et s'adapte à différentes résolutions d'écran

## 🤝 Contributions

N'hésitez pas à proposer des améliorations ou signaler des bugs !

---

**Auteur** : Marouan EL-HAMDEOUI (MaXelDev)  
**Dernière mise à jour** : 2026
