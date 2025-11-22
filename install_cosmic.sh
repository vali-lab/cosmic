
# 2️⃣ Colle tout le script Bash dedans (sans taper dans le terminal directement)
# 3️⃣ Sauvegarde et quitte (Ctrl+O, Entrée, Ctrl+X)

# 4️⃣ Rends-le exécutable
chmod +x install_cosmic.sh

# 5️⃣ Exécute le script
./install_cosmic.sh
#!/bin/bash

# -----------------------------
# Script d'installation COSMIC
# -----------------------------
# Objectifs :
# 1. Créer un dossier de projet COSMIC
# 2. Créer un environnement virtuel Python 3.14
# 3. Activer l'environnement
# 4. Installer pip, setuptools et wheel à jour
# 5. Mettre en place des alias temporaires pour ce terminal

# 1️⃣ Création du dossier COSMIC
PROJECT_DIR=~/COSMIC
mkdir -p "$PROJECT_DIR"
cd "$PROJECT_DIR" || exit
echo "📁 Dossier COSMIC créé : $PROJECT_DIR"

# 2️⃣ Création de l'environnement virtuel
python3 -m venv venv
echo "🟢 Environnement virtuel créé : $PROJECT_DIR/venv"

# 3️⃣ Activation de l'environnement virtuel
source venv/bin/activate
echo "⚡ Environnement virtuel activé : $(which python)"

# 4️⃣ Mise à jour de pip, setuptools et wheel
pip install --upgrade pip setuptools wheel
echo "✅ pip, setuptools et wheel à jour"

# 5️⃣ Aliases temporaires pour ce terminal
alias python='python3'
alias pip='python3 -m pip'
echo "🔗 Aliases python/pip définis pour ce terminal"

# 6️⃣ Instructions finales
echo ""
echo "🎉 Tout est prêt pour le projet COSMIC !"
echo "Pour activer l'environnement à tout moment :"
echo "cd $PROJECT_DIR && source venv/bin/activate"
echo "Pour désactiver l'environnement : deactivate"

