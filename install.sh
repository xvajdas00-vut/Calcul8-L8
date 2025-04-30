#!/bin/bash

# List of your Python application base names (without .py extension)
APPS=("Calcul8" "l8compute" "l8profiling")
USER_DESKTOP="$HOME/Desktop"
INSTALL_DIR="/opt/Calcul8-L8"
ICON_DIR="/usr/share/icons/hicolor/64x64/apps"
PYTHON_PATH="/usr/bin/python3"

# Function to detect distro
get_distro() {
    if [[ -f /etc/os-release ]]; then
        source /etc/os-release
        echo $ID
    else
        uname
    fi
}

DISTRO=$(get_distro)

# Install Python and pip if on Ubuntu
if [[ "$DISTRO" == "ubuntu" ]]; then
    echo "Ubuntu detected. Installing Python and pip..."
    sudo apt update
    sudo apt install -y python3 python3-pip
else
    echo "Automatic Python installation is only supported on Ubuntu."
fi

# Install requirements if requirements.txt exists
if [[ -f requirements.txt ]]; then
    echo "Installing Python requirements from requirements.txt..."
    python3 -m pip install --upgrade pip
    python3 -m pip install -r requirements.txt
else
    echo "No requirements.txt found."
fi

# Create install directory
sudo mkdir -p "$INSTALL_DIR"

# Build and install each app
for APP in "${APPS[@]}"; do
    # Build executable with PyInstaller
    echo "Building $APP with PyInstaller..."
    pyinstaller --onefile "$APP"

    # Move executable to install dir
    sudo mv "dist/$APP" "$INSTALL_DIR/$APP"
    sudo chmod +x "$INSTALL_DIR/$APP"

    # Copy icon
    if [[ -f "$APP.png" ]]; then
        sudo cp "$APP.png" "$ICON_DIR/$APP.png"
    else
        echo "Warning: Icon $APP.png not found."
    fi

    # Create .desktop launcher
DESKTOP_FILE="[Desktop Entry]
Type=Application
Encoding=UTF-8
Name=$APP
Comment=Launch $APP
Exec=$INSTALL_DIR/$APP
Icon=$ICON_DIR/$APP.png
Terminal=false"

    # Write .desktop file to applications and desktop
    echo "$DESKTOP_FILE" | sudo tee "/usr/share/applications/$APP.desktop" > /dev/null
    echo "$DESKTOP_FILE" > "$USER_DESKTOP/$APP.desktop"

    # Make desktop launcher executable
    chmod +x "$USER_DESKTOP/$APP.desktop"
done

# Cleanup PyInstaller build artifacts
rm -rf build dist __pycache__ *.spec

echo "Installation complete. Your apps should now be available from the desktop and system menu."
