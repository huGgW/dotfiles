#!/bin/bash

OS=`uname`
StowOnHome="stow -v --target $HOME"

stow_common() {
    mkdir -p "$HOME/.agents/skills"
    mkdir -p "$HOME/.config/opencode"
    mkdir -p "$HOME/.config/herdr"
    mkdir -p "$HOME/.config/nvim"
    mkdir -p "$HOME/.pi/agent"

    $StowOnHome \
        ghostty \
        ideavim \
        nvim \
        neovide \
        starship \
        tmux \
        herdr \
        yazi \
        zsh \
        zed \
        agent_rules \
        opencode \
        pi
}

stow_macos() {
    mkdir -p "$HOME/.config/karabiner"
    mkdir -p "$HOME/.config/rex"
    mkdir -p "$HOME/.config/rift"

    $StowOnHome \
        aerospace \
        rift \
        karabiner \
        rex \
        hammerspoon
}

stow_linux() {
    $StowOnHome \
        kanata
}

# stow
echo "stow common configs..."
stow_common
if [ "$OS" = "Darwin" ]; then
    echo "stow macos configs..."
    stow_macos
elif [ "$OS" = "Linux" ]; then
    echo "stow linux configs..."
    stow_linux
else
    echo "unknown os: $OS"
fi
