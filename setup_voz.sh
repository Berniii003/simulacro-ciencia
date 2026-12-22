#!/bin/bash
# Voz natural de SIMULACRO, CUERPO EN JAQUE y BILLETE SOLO IDA (VoxCPM2 + Whisper para revisarla). Unos 2 min y 9 GB la primera vez.
# La llama setup.sh. Si falla no pasa nada: voz.py graba con la voz de respaldo y lo dice.
set -e
D=${MODELS:-$HOME/models}/voxcpm; mkdir -p "$D/m" "$D/w"
baja() { [ -s "$2" ] || { curl -sfL --retry 3 -o "$2.tmp" "https://huggingface.co/$1" && mv "$2.tmp" "$2"; }; }
VOX=openbmb/VoxCPM2/resolve/7936080b41163874f38610f46f438e2c0757f9fd
WHI=Systran/faster-whisper-small/resolve/536b0662742c02347bc0e980a01041f333bce120
( for f in config.json special_tokens_map.json tokenization_voxcpm2.py tokenizer.json tokenizer_config.json audiovae.pth model.safetensors; do baja $VOX/$f "$D/m/$f"; done
  for f in config.json tokenizer.json vocabulary.txt model.bin; do baja $WHI/$f "$D/w/$f"; done ) & BAJADA=$!
if [ ! -f "$D/v/listo" ]; then
  # PyTorch para CPU desde conda-forge: el de PyPI arrastra 5 GB de CUDA que aquí no sirven
  T=$(mktemp -d); curl -sfL --retry 3 -o "$T/mm" https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64; chmod +x "$T/mm"
  rm -rf "$D/v"; "$T/mm" create -y -q -r "$T/r" -p "$D/v" -c conda-forge --always-copy python=3.11 "pytorch=2.14.1=cpu*" torchaudio pip >/dev/null 2>&1
  "$D/v/bin/python" -m pip install -q --root-user-action=ignore --no-deps voxcpm==2.0.3 2>/dev/null
  "$D/v/bin/python" -m pip install -q --root-user-action=ignore transformers==5.27.1 einops librosa safetensors soundfile pydantic tqdm inflect wetext pyyaml regex huggingface_hub argbind faster-whisper 2>"$D/pip.log"   # sus quejas por paquetes opcionales de voxcpm son normales
  rm -rf "$T"; touch "$D/v/listo"
fi
wait $BAJADA
echo "voz natural lista"
