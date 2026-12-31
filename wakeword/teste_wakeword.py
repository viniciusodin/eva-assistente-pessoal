r"""Teste local de wake word da EVA no PC.

Etapa 1: valida microfone + openWakeWord com o modelo pronto hey_jarvis.
Etapa 2: troca MODEL pelo modelo customizado hey_eva.onnx quando ele existir.

Uso no Windows (PowerShell):
    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install openwakeword pyaudio numpy
    python teste_wakeword.py

Nenhum áudio sai do computador. Ctrl+C encerra.
"""

from __future__ import annotations

import time

import numpy as np
import openwakeword
import pyaudio
from openwakeword.model import Model

# Troque para o caminho do modelo customizado quando treinarmos o Hey Eva:
# MODEL = "hey_eva.onnx"
MODEL = "hey_jarvis"
THRESHOLD = 0.5
COOLDOWN_SECONDS = 2.0
CHUNK = 1280  # 80 ms a 16 kHz, tamanho recomendado pelo openWakeWord


def main() -> None:
    if MODEL == "hey_jarvis":
        openwakeword.utils.download_models(["hey_jarvis"])

    model = Model(wakeword_models=[MODEL], inference_framework="onnx")
    audio = pyaudio.PyAudio()
    stream = audio.open(
        rate=16000,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=CHUNK,
    )

    phrase = "Hey Jarvis" if MODEL == "hey_jarvis" else "Hey Eva"
    print(f"Ouvindo localmente. Diga: {phrase}")
    print("Ctrl+C para encerrar.")
    last_detection = 0.0

    try:
        while True:
            raw = stream.read(CHUNK, exception_on_overflow=False)
            frame = np.frombuffer(raw, dtype=np.int16)
            scores = model.predict(frame)
            score = max(scores.values(), default=0.0)
            now = time.monotonic()

            if score >= THRESHOLD and now - last_detection >= COOLDOWN_SECONDS:
                last_detection = now
                print(f"ACORDOU! {phrase} detectado (confianca {score:.2f})")
                if MODEL == "hey_jarvis":
                    print("Microfone e wake word validados. Proximo passo: treinar Hey Eva.")
                else:
                    print("Estou aqui, Vinicius. Pode falar.")
    except KeyboardInterrupt:
        print("\nTeste encerrado.")
    finally:
        stream.stop_stream()
        stream.close()
        audio.terminate()


if __name__ == "__main__":
    main()
