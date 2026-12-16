# Línea empresarial y financiera

Aquí se agrupará el código de adquisición, diagnóstico, procesamiento y exploración financiera. Al 16 de diciembre de 2026 se documenta el procedimiento de consolidación; todavía no existen scripts financieros de descarga o diagnóstico ni series adquiridas. Los notebooks físicos y `codigo/omni.py` conservan su ubicación.

## Procedimiento de consolidación documental

El [inventario unificado](../../docs/investigacion_empresas_candidatas/empresas_candidatas.csv) se revisa directamente contra las dos investigaciones. Sus [convenciones y decisiones](../../docs/investigacion_empresas_candidatas/README.md) definen identidades históricas, casos no elegibles, campos e identificadores. Por su tamaño y el carácter interpretativo de los vínculos, no se incorpora un script de consolidación. Las equivalencias son decisiones documentales, no reglas derivadas del nombre comercial o ticker.

Para mantenerlo:

1. Revisar las filas empresariales iniciales, las relaciones de `entidades_y_proxies.csv` y las combinaciones de `disponibilidad_financiera.csv`, manteniendo los originales como fuentes independientes.
2. Identificar emisor y tramo bursátil. Consolidar coincidencias de identidad; separar reorganizaciones sin continuidad acreditada. Registrar información desconocida como pendiente y conservar las restricciones por evento.
3. Recuperar mecanismo, relación, sujeto de la clase documental y limitaciones. Añadir referencias con prefijo de investigación, eventos, fuentes y filas originales; no convertir un proveedor o accionista en operador afectado.
4. Guardar el CSV en UTF-8, con coma como delimitador y ` | ` para listas. Revisar que no se pierdan campos entre comillas al editarlo en una hoja de cálculo.
5. Contrastar cobertura de IDs: 14 iniciales y 16 complementarios, tres coincidencias y desdoblamiento de United dan 28 registros. Revisar claves duplicadas, diferencias históricas, eventos y referencias contra los originales; actualizar conteos y documentación si cambia el universo.

## Investigación financiera pendiente

Primero se revisarán los proveedores ya mencionados; después se probará Yahoo Finance mediante yfinance para instrumentos identificables y se evaluarán alternativas cuando falte cobertura. Las bases históricas o académicas se considerarán si su aportación justifica el esfuerzo. CMP98, NSH99, UAL-HIST y Gazprom requieren resolver el instrumento antes de buscar una serie; TSAT y CGN no permiten recuperar sus episodios anteriores a cotización mediante el ticker posterior.

La comprobación posterior deberá registrar instrumento, fuente, mercado, moneda, acceso y redistribución, frecuencia, cobertura preliminar, primera y última observación efectivas, ajustes y limitaciones. Una fecha de cotización o muestra puntual no sustituye una comprobación de cobertura. Se buscarán series diarias continuas con historia previa suficiente, precios ajustados, volumen y acciones corporativas. Intradía, opciones y volatilidad implícita se evaluarán después si resultan pertinentes.

## Convenciones para el desarrollo posterior

- Implementar adquisición y diagnóstico preferentemente en scripts Python independientes, con funciones importables y un punto de entrada protegido por `if __name__ == "__main__":`.
- Reservar notebooks principalmente para explorar, visualizar, interpretar y comunicar; importar funciones reutilizables sin duplicarlas.
- Construir rutas portables desde la ubicación del archivo o la raíz del proyecto, por ejemplo mediante `pathlib`, con compatibilidad razonable entre Windows y Linux.
- Mantener adquisición y diagnóstico en esta carpeta; incorporar procesamiento y exploración cuando exista trabajo concreto. No crear archivos vacíos, paquetes ni configuración adicional sin necesidad.

Los nombres futuros `consolidar_empresas.py`, `verificar_disponibilidad.py`, `descargar_datos.py` y `01_exploracion_bursatil.ipynb` son orientativos. No se proporcionan instrucciones de ejecución de archivos inexistentes. Esta intervención no consulta proveedores, instala dependencias ni implementa adquisición o diagnóstico.
