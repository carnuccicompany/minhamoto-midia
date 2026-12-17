#!/bin/bash
# Script de preparo do ambiente na nuvem (claude.ai/code). Roda como root no Ubuntu.
# Cole no campo "Setup script" do ambiente: bash agencia/estudio/nuvem/setup.sh  (ou o conteúdo inteiro)
set -e
apt-get update -qq && apt-get install -y -qq ffmpeg fonts-dejavu-core >/dev/null
pip install -q numpy scipy pillow faster-whisper
echo "estúdio pronto: $(ffmpeg -version | head -1)"
