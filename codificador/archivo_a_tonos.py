import sys
import numpy as np
import wave

def archivo_a_tonos(archivo_entrada, archivo_salida='datos.wav'):
    # Leer archivo
    with open(archivo_entrada, 'rb') as f:
        datos = f.read()
    
    # Parámetros de audio
    sample_rate = 44100
    bit_duration = 0.01  # 10ms por bit = 100 bits/segundo
    freq_0 = 1000  # Hz para bit 0
    freq_1 = 2000  # Hz para bit 1
    
    samples_per_bit = int(sample_rate * bit_duration)
    
    # Convertir bytes a bits
    bits = []
    for byte in datos:
        for i in range(8):
            bits.append((byte >> (7-i)) & 1)
    
    # Generar tonos
    audio = []
    for bit in bits:
        freq = freq_1 if bit else freq_0
        t = np.linspace(0, bit_duration, samples_per_bit, False)
        tone = np.sin(2 * np.pi * freq * t)
        audio.extend(tone)
    
    # Normalizar y convertir a int16
    audio = np.array(audio)
    audio = (audio * 32767).astype(np.int16)
    
    # Guardar WAV
    with wave.open(archivo_salida, 'w') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(audio.tobytes())
    
    duracion = len(bits) * bit_duration
    print(f"✓ Audio generado: {archivo_salida}")
    print(f"  Tamaño original: {len(datos)} bytes")
    print(f"  Bits totales: {len(bits)}")
    print(f"  Duración: {duracion:.1f} segundos")
    print(f"  Velocidad: 100 bits/seg (12.5 bytes/seg)")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python3 archivo_a_tonos.py <archivo> [salida.wav]")
        sys.exit(1)
    
    archivo = sys.argv[1]
    salida = sys.argv[2] if len(sys.argv) > 2 else 'datos.wav'
    
    try:
        archivo_a_tonos(archivo, salida)
    except ImportError:
        print("Error: Instala numpy con: pip3 install numpy")
