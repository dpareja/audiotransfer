# Codificador - Archivo a Audio

Convierte archivos a audio usando tonos de frecuencia (FSK).

## Instalación

```bash
pip3 install -r requirements.txt
```

O si da error:
```bash
pip3 install -r requirements.txt --break-system-packages
```

## Uso

```bash
python3 archivo_a_tonos.py <archivo> [salida.wav]
```

## Ejemplo

```bash
python3 archivo_a_tonos.py ../aplicar_config.py datos.wav
```

## Características

- Velocidad: 100 bits/segundo (12.5 bytes/seg)
- Frecuencias: 1000 Hz (bit 0), 2000 Hz (bit 1)
- Sin pérdida de datos
