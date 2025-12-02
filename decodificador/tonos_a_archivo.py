import sys
import numpy as np
import wave

def tonos_a_archivo(audio_entrada, archivo_salida):
    # Leer WAV
    with wave.open(audio_entrada, 'r') as wav:
        sample_rate = wav.getframerate()
        frames = wav.readframes(wav.getnframes())
        audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32767.0
    
    # Parámetros
    bit_duration = 0.01
    samples_per_bit = int(sample_rate * bit_duration)
    freq_0 = 1000
    freq_1 = 2000
    
    # Decodificar bits
    bits = []
    for i in range(0, len(audio), samples_per_bit):
        chunk = audio[i:i+samples_per_bit]
        if len(chunk) < samples_per_bit // 2:
            break
        
        # FFT para detectar frecuencia dominante
        fft = np.fft.fft(chunk)
        freqs = np.fft.fftfreq(len(chunk), 1/sample_rate)
        
        # Energía en cada frecuencia
        energy_0 = np.abs(fft[np.abs(freqs - freq_0) < 100]).sum()
        energy_1 = np.abs(fft[np.abs(freqs - freq_1) < 100]).sum()
        
        bits.append(1 if energy_1 > energy_0 else 0)
    
    # Convertir bits a bytes
    datos = bytearray()
    for i in range(0, len(bits), 8):
        if i + 8 <= len(bits):
            byte = 0
            for j in range(8):
                byte = (byte << 1) | bits[i+j]
            datos.append(byte)
    
    # Guardar archivo
    with open(archivo_salida, 'wb') as f:
        f.write(datos)
    
    print(f"✓ Archivo decodificado: {archivo_salida}")
    print(f"  Tamaño: {len(datos)} bytes")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python3 tonos_a_archivo.py <audio.wav> <archivo_salida>")
        sys.exit(1)
    
    try:
        tonos_a_archivo(sys.argv[1], sys.argv[2])
    except ImportError:
        print("Error: Instala numpy con: pip3 install numpy")
