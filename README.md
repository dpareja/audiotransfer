# AudioTransfer

Sistema de transferencia de archivos mediante audio usando modulación FSK (Frequency Shift Keying).

## Descripción

AudioTransfer permite transferir archivos entre computadores usando únicamente audio, similar a como funcionaban los módems antiguos. El sistema codifica los datos binarios en tonos de frecuencia que pueden ser reproducidos por altavoces y capturados por micrófonos.

## Características

- ✓ Transferencia sin cables ni red
- ✓ Velocidad: 100 bits/segundo (12.5 bytes/seg)
- ✓ Sin pérdida de datos (recuperación exacta)
- ✓ Usa modulación FSK (1000 Hz para bit 0, 2000 Hz para bit 1)
- ✓ Compatible con cualquier sistema de audio

## Estructura del Proyecto

```
audiotransfer/
├── codificador/          # Convierte archivos a audio
│   ├── archivo_a_tonos.py
│   ├── requirements.txt
│   └── README.md
└── decodificador/        # Convierte audio a archivos
    ├── tonos_a_archivo.py
    ├── requirements.txt
    └── README.md
```

## Uso Rápido

### En el computador origen (Codificar)

```bash
cd codificador
pip3 install -r requirements.txt
python3 archivo_a_tonos.py mi_archivo.txt datos.wav
```

### En el computador destino (Decodificar)

```bash
cd decodificador
pip3 install -r requirements.txt
python3 tonos_a_archivo.py datos.wav archivo_recuperado.txt
```

## Proceso de Transferencia

1. **Codificar**: Convierte el archivo a un archivo WAV con tonos
2. **Transferir**: Reproduce el audio en un computador y grábalo en otro
3. **Decodificar**: Convierte el audio grabado de vuelta al archivo original

## Verificación

Verifica que el archivo se transfirió correctamente:

```bash
md5sum archivo_original archivo_recuperado
```

Los checksums deben ser idénticos.

## Requisitos

- Python 3.6+
- NumPy

## Casos de Uso

- Transferir archivos entre computadores sin conexión de red
- Backup de datos usando audio
- Transferencia de configuraciones en entornos aislados
- Educación sobre modulación digital y comunicaciones

## Limitaciones

- Velocidad limitada (12.5 bytes/seg)
- Requiere ambiente silencioso para mejor calidad
- Archivos grandes requieren tiempo considerable

## Licencia

MIT

## Autor

Daniel Pareja
