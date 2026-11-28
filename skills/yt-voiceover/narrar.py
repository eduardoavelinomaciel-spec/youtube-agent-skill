#!/usr/bin/env python3
"""Narração em português do Brasil com Kokoro TTS (local, grátis).

Instalar:  pip install kokoro soundfile espeakng-loader numpy
Testar:    python narrar.py --testar
Narrar:    python narrar.py roteiro.txt --voz pf_dora --saida narracao.wav
"""
import argparse
import sys

import numpy as np
import soundfile as sf
from kokoro import KPipeline

VOZES = ["pf_dora", "pm_alex", "pm_santa"]
SR = 24000
AMOSTRA = (
    "Olá! Eu sou uma voz do Kokoro em português do Brasil. "
    "Esse é um teste para você escolher a voz que mais combina com o seu canal."
)


def sintetizar(pipe, texto, voz, velocidade):
    partes = [np.asarray(a) for _, _, a in pipe(texto, voice=voz, speed=velocidade)]
    if not partes:
        sys.exit("Nada foi gerado: o texto está vazio?")
    return np.concatenate(partes)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("roteiro", nargs="?", help="arquivo .txt com o texto")
    ap.add_argument("--voz", default="pf_dora", choices=VOZES)
    ap.add_argument("--saida", default="narracao.wav")
    ap.add_argument("--velocidade", type=float, default=1.0)
    ap.add_argument("--testar", action="store_true", help="gera uma amostra de cada voz")
    args = ap.parse_args()

    pipe = KPipeline(lang_code="p")  # p = português do Brasil

    if args.testar:
        for v in VOZES:
            print(f"Gerando {v}...")
            sf.write(f"{v}.wav", sintetizar(pipe, AMOSTRA, v, args.velocidade), SR)
        print("Pronto: pf_dora.wav, pm_alex.wav, pm_santa.wav")
        return

    if not args.roteiro:
        ap.error("informe o arquivo do roteiro ou use --testar")
    with open(args.roteiro, encoding="utf-8") as f:
        texto = f.read().strip()
    audio = sintetizar(pipe, texto, args.voz, args.velocidade)
    sf.write(args.saida, audio, SR)
    print(f"{args.saida}: voz {args.voz}, {len(audio) / SR:.1f}s")


if __name__ == "__main__":
    main()
