# Entornos de Python

Para reproducir el modelo definitivo sólo se necesita [requirements.txt](../requirements.txt), en la raíz, con Python 3.10.12. Los archivos de esta carpeta documentan los entornos de etapas anteriores. No deben instalarse junto con el definitivo.

| Archivo | Python | Para qué se usó |
|---|---|---|
| `requirements-fisico-historico.txt` | 3.11.9 | Exploración física inicial (cuadernos 01 a 03) |
| `requirements-fisica-b3.txt` | 3.11.9 | Se añade al anterior para el calendario bursátil provisional |
| `requirements-procesamiento.txt` | 3.10.12 | Procesamiento financiero |
| `requirements-conjunta-b3.txt` | 3.10.12 | Lo anterior más sincronización y diagnóstico conjunto |
| `requirements-estimacion-b3.txt` | 3.10.12 | Lo anterior más estimación |

Los tres últimos están contenidos, con las mismas versiones, en el `requirements.txt` definitivo.

## Correspondencia con los manifiestos

Los manifiestos y registros históricos citan estos archivos por su ubicación anterior. Las versiones de los paquetes no cambiaron. En dos archivos cambió una línea de ruta o un comentario de instalación, y por eso su huella es distinta.

| Ruta anterior | Ruta actual | SHA-256 anterior | SHA-256 actual |
|---|---|---|---|
| `requirements.txt` | `entornos/requirements-fisico-historico.txt` | `37f56031b3d98e519ea693f32e0e119992571f8e4cd7b70be0b1fc8d5ed0846f` | igual |
| `entornos/requirements-entrega-b3.txt` | `requirements.txt` | `b5f5d34869a8baa3071abc66fe4f68cba5427593c8d7ba3226ba32ab79e17c12` | igual |
| `requirements-fisica-b3.txt` | `entornos/requirements-fisica-b3.txt` | `66e9a4122a2c1d3959895eb1960fd98318b7ada7e636de048d1505737252b19a` | `b30deb71e99b0076b09b45fe38b8a6c10f03601802a96aa3263602ea47322f5b` |
| `requirements-conjunta-b3.txt` | `entornos/requirements-conjunta-b3.txt` | `3a6fefece0bbdebe06600a711661fa1074a01b15f86916ea133a88205e5861b3` | `b1314bd56dcb9ce828018c18a5280bc70ab4b79f416edae07ab0ff14e65ed58c` |
| `requirements-estimacion-b3.txt` | `entornos/requirements-estimacion-b3.txt` | `683885ddda99ecc149249c6026e1a07ffeebfccf53d6a6aa2bc580cbd8e01b30` | igual |
| `codigo/financiero/requirements-procesamiento.txt` | `entornos/requirements-procesamiento.txt` | `01b03809f2a854ba2832c2215da0c4b5a3ee1612cb91af7f4a59b88bf058e7da` | igual |
