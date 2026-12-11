# Bitácora del producto en pareja

| Fecha | Decisión o incidencia | Evidencia |
|---|---|---|
| 05-12-2026 | Conservar la numeración docente para consultar los mismos puntos en las dos interfaces. | src/malla_2d.py, apdl/malla_base.mac y tests/test_malla.py |
| 05-12-2026 | Implementar una referencia independiente y comprobarla con sección homogénea y cálculo manual del caso base. | tests/test_referencia.py y salidas/pruebas.txt |
| 05-12-2026 | Intentar el inicio de Ansys con Python, PyMAPDL, macro APDL y estudio de convergencia. El lanzador indicó “Failed to auto-detect MAPDL executable: EOF when reading a line”. | python src/verificar_instalacion.py; salidas/diagnostico_motor.txt y registros de las fases |
| 05-12-2026 | Dejar sin seleccionar la malla para el barrido hasta obtener reacciones, flecha y tensiones en las tres mallas. | salidas/seleccion.json y salidas/verificacion.csv |

### Registro de las integrantes
Almendra Olivares y Viviana Pérez integran el equipo. Esta versión cuenta con asistencia de IA descrita en USO_IA.md. Queda por registrar qué revisó y ejecutó cada integrante en el laboratorio. Anotar fecha, archivo, comprobación cruzada, hallazgo y corrección. Los registros disponibles no acreditan que esa revisión o la comunicación al docente ya se hayan realizado.

## 2026-12-11
Viviana ejecutó M1, M2 y M3 en ANSYS Student 2026 R1 GUI y compartió capturas de *STATUS. ChatGPT apoyó la transcripción, verificación y actualización del informe. M2 cumple los criterios APDL. Pendiente: revisión cruzada real de Almendra, PyMAPDL y commit final.

Viviana ejecutó los nueve casos de sensibilidad APDL y compartió los TXT originales; P32 se recuperó mediante ejecución individual. ChatGPT apoyó el postproceso y la revisión de equilibrio y proporcionalidad.
