#!/usr/bin/env bash
# Helper to install Sidhu AI as an executable command in ~/.bin
# and prepare it for Android home screen shortcut.

BIN_DIR="$HOME/.bin"
mkdir -p "$BIN_DIR"

TARGET="$BIN_DIR/sidhu-ai"
cat << 'EOF' > "$TARGET"
#!/data/data/com.termux/files/usr/bin/bash
cd /data/data/com.termux/files/home/dark-gemini
python3 sidhu_ai.py "$@"
EOF

chmod +x "$TARGET"

echo "[+] Sidhu AI installed to $TARGET"
echo "[+] Ensure $HOME/.bin is in your PATH (added to .bashrc / .zshrc)."

# Ensure PATH is updated in bashrc/zshrc
if ! grep -q "\.bin" "$HOME/.bashrc" 2>/dev/null; then
    echo 'export PATH="$HOME/.bin:$PATH"' >> "$HOME/.bashrc"
fi
if [ -f "$HOME/.zshrc" ] && ! grep -q "\.bin" "$HOME/.zshrc" 2>/dev/null; then
    echo 'export PATH="$HOME/.bin:$PATH"' >> "$HOME/.zshrc"
fi

echo ""
echo "=============================================="
echo "HOW TO PUT SIDHU AI ON YOUR ANDROID HOME SCREEN:"
echo "=============================================="
echo "1. Install 'Termux:Widget' or use Android home screen shortcuts."
echo "2. Long press your home screen -> Widgets -> Termux -> Shortcut."
echo "3. Select: $TARGET"
echo "4. Name it 'Sidhu AI' and tap Add!"
echo "=============================================="
