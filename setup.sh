#!/bin/bash
# Prepara el entorno de producción (una vez por sesión).
set -e
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi opencv-python-headless pillow >/dev/null 2>&1
export MODELS=${MODELS:-$HOME/models}
mkdir -p "$MODELS"
[ -f "$MODELS/kokoro-v1.0.onnx" ] || curl -sL -o "$MODELS/kokoro-v1.0.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f "$MODELS/voices-v1.0.bin" ] || curl -sL -o "$MODELS/voices-v1.0.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || (apt-get install -y -qq ffmpeg >/dev/null 2>&1 || true)
echo "listo: MODELS=$MODELS"
