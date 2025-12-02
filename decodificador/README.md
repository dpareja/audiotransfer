# Decodificador - Audio a Archivo

Convierte audio con tonos FSK de vuelta al archivo original.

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
python3 tonos_a_archivo.py <audio.wav> <archivo_salida>
```

## Ejemplo

```bash
python3 tonos_a_archivo.py datos.wav archivo_recuperado.py
```

## Verificación

Verifica que el archivo se recuperó correctamente:
```bash
md5sum archivo_original archivo_recuperado
```

## Características

- Decodifica tonos FSK (1000 Hz y 2000 Hz)
- Recuperación exacta del archivo original
