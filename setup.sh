#!/bin/bash
# Prepara el entorno de producción (una vez por sesión).
set -e
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi opencv-python-headless pillow >/dev/null 2>&1
export MODELS=${MODELS:-$HOME/models}
mkdir -p "$MODELS"
[ -f "$MODELS/kokoro-v1.0.onnx" ] || curl -sL -o "$MODELS/kokoro-v1.0.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f "$MODELS/voices-v1.0.bin" ] || curl -sL -o "$MODELS/voices-v1.0.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || (apt-get install -y -qq ffmpeg >/dev/null 2>&1 || true)
# Voz de Golpe Maestro: Supertonic 3 (31 idiomas, gratuita), publicada en GitHub por sherpa-onnx
pip install --break-system-packages -q sherpa-onnx >/dev/null 2>&1
ST=sherpa-onnx-supertonic-3-tts-int8-2026-05-11
if [ ! -f "$MODELS/$ST/voice.bin" ]; then
  curl -sfL -o "$MODELS/st.tbz" "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$ST.tar.bz2"
  tar xjf "$MODELS/st.tbz" -C "$MODELS" --no-same-owner && rm "$MODELS/st.tbz"
fi
bash "$(dirname "$0")/setup_voz.sh" || echo "AVISO: sin voz natural en esta sesión; voz.py usará la de respaldo"
echo "listo: MODELS=$MODELS"
