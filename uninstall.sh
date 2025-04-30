#!/bin/bash

APP="Calcul8"
USER_DESKTOP="$(xdg-user-dir DESKTOP)"
INSTALL_DIR="/opt/Calcul8-L8"
ICON_DIR="/usr/share/icons/hicolor/64x64/apps"
DESKTOP_ENTRY="/usr/share/applications/$APP.desktop"
USER_DESKTOP_ENTRY="$USER_DESKTOP/$APP.desktop"

echo "Starting uninstallation of $APP..."

# Remove the installed application directory
if [[ -d "$INSTALL_DIR" ]]; then
    echo "Removing install directory: $INSTALL_DIR"
    sudo rm -rf "$INSTALL_DIR"
else
    echo "Install directory not found: $INSTALL_DIR"
fi

# Remove the icon
if [[ -f "$ICON_DIR/$APP.png" ]]; then
    echo "Removing icon: $ICON_DIR/$APP.png"
    sudo rm -f "$ICON_DIR/$APP.png"
else
    echo "Icon not found: $ICON_DIR/$APP.png"
fi

# Remove the desktop entry from system applications
if [[ -f "$DESKTOP_ENTRY" ]]; then
    echo "Removing system desktop entry: $DESKTOP_ENTRY"
    sudo rm -f "$DESKTOP_ENTRY"
else
    echo "System desktop entry not found: $DESKTOP_ENTRY"
fi

# Remove the desktop entry from user's desktop
if [[ -f "$USER_DESKTOP_ENTRY" ]]; then
    echo "Removing user desktop entry: $USER_DESKTOP_ENTRY"
    rm -f "$USER_DESKTOP_ENTRY"
else
    echo "User desktop entry not found: $USER_DESKTOP_ENTRY"
fi

# Optionally remove build artifacts if present (if script is run from source dir)
echo "Cleaning up build artifacts if present..."
rm -rf build dist __pycache__ *.spec bin include lib lib64 pyvenv.cfg

echo "Uninstallation complete."
