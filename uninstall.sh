#!/bin/bash

# List of your application base names (without extension)
APPS=("Calcul8" "l8compute" "l8profiling")
USER_DESKTOP="$HOME/Desktop"
INSTALL_DIR="/opt/Calcul8-L8"
ICON_DIR="/usr/share/icons/hicolor/64x64/apps"
PYTHON_PATH="/usr/bin/python3"

echo "Uninstalling applications..."

for APP in "${APPS[@]}"; do
    # Remove executable
    if [[ -f "$INSTALL_DIR/$APP" ]]; then
        sudo rm -f "$INSTALL_DIR/$APP"
        echo "Removed $INSTALL_DIR/$APP"
    fi

    # Remove icon
    if [[ -f "$ICON_DIR/$APP.png" ]]; then
        sudo rm -f "$ICON_DIR/$APP.png"
        echo "Removed $ICON_DIR/$APP.png"
    fi

    # Remove .desktop launcher from applications
    if [[ -f "/usr/share/applications/$APP.desktop" ]]; then
        sudo rm -f "/usr/share/applications/$APP.desktop"
        echo "Removed /usr/share/applications/$APP.desktop"
    fi

    # Remove .desktop launcher from user's desktop
    if [[ -f "$USER_DESKTOP/$APP.desktop" ]]; then
        rm -f "$USER_DESKTOP/$APP.desktop"
        echo "Removed $USER_DESKTOP/$APP.desktop"
    fi
done

# Optionally remove empty install directory
if [[ -d "$INSTALL_DIR" ]] && [[ -z "$(ls -A $INSTALL_DIR)" ]]; then
    sudo rmdir "$INSTALL_DIR"
    echo "Removed empty $INSTALL_DIR"
fi

echo "Uninstallation mostly complete, you can manualy uninstall python and pip, but it might break your system."
