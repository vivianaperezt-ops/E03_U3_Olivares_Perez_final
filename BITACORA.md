# Bitácora del producto en pareja

| Fecha | Decisión o incidencia | Evidencia |
|---|---|---|
| 05-12-2026 | Conservar la numeración docente para consultar los mismos puntos en las dos interfaces. | src/malla_2d.py, apdl/malla_base.mac y tests/test_malla.py |
| 05-12-2026 | Implementar una referencia independiente y comprobarla con sección homogénea y cálculo manual del caso base. | tests/test_referencia.py y salidas/pruebas.txt |
| 05-12-2026 | Intentar el inicio de Ansys con Python, PyMAPDL, macro APDL y estudio de convergencia. El lanzador indicó “Failed to auto-detect MAPDL executable: EOF when reading a line”. | python src/verificar_instalacion.py; salidas/diagnostico_motor.txt y registros de las fases |
| 05-12-2026 | Dejar sin seleccionar la malla para el barrido hasta obtener reacciones, flecha y tensiones en las tres mallas. | salidas/seleccion.json y salidas/verificacion.csv |

### Registro de las integrantes
Almendra Olivares y Viviana Pérez integran el equipo. Esta versión cuenta con asistencia de IA descrita en USO_IA.md. Las contribuciones y la revisión cruzada confirmadas por Viviana se registran al cierre del 11-12-2026. No consta comunicación al docente.

## 2026-12-11
Viviana ejecutó M1, M2 y M3 en ANSYS Student 2026 R1 GUI y compartió capturas de *STATUS. ChatGPT apoyó la transcripción, verificación y actualización del informe. M2 cumple los criterios APDL. En ese momento estaban pendientes la revisión cruzada, PyMAPDL y el commit final.

Viviana ejecutó los nueve casos de sensibilidad APDL y compartió los TXT originales; P32 se recuperó mediante ejecución individual. ChatGPT apoyó el postproceso y la revisión de equilibrio y proporcionalidad.

Viviana localizó Python incluido en ANSYS, creó un entorno virtual, instaló dependencias, diagnosticó errores gRPC y memoria y ejecutó el flujo completo con 256 MB de RAM solicitada y un procesador. Evidencia: las tres carpetas de ejecución exitosas del 11-12-2026 a las 10:40 y los CSV. ChatGPT revisó los resultados y actualizó el informe. Equivalencia M1 y selección M2 comprobadas. 

### Cierre y revisión cruzada (11-12-2026)
- Almendra Olivares: informe, gestión de GitHub y comprobación de resultados.
- Viviana Pérez: APDL, configuración y ejecución de PyMAPDL, diagnóstico de memoria y simulaciones.
- Revisión cruzada: entrega y revisión general del producto, según confirmación de Viviana. No se atribuyen verificaciones específicas adicionales que no hayan sido descritas.
