# Evaluación 3 · Viga bicapa de madera y hormigón
**Almendra Olivares y Viviana Pérez** · Herramientas Computacionales, USACH.

## Estado del proyecto
La referencia analítica se ejecutó para nueve combinaciones de carga y módulo. Pasaron las ocho pruebas de geometría, carga y referencia. En esta versión el lanzador no encontró el ejecutable MAPDL. La campaña inicial PyMAPDL quedó sin resultados. Posteriormente se resolvieron tres mallas en APDL GUI; véase actualización al final. Fecha y diagnóstico en BITACORA.md. El informe refleja ese estado.

## Reproducir en VS Code
1. Extraer el ZIP en una carpeta nueva y abrir en VS Code la carpeta con este README. Seleccionar Python del laboratorio, con licencia y motor Ansys Mechanical APDL instalados. Para un entorno local de Windows usar los siguientes comandos en la terminal. En Linux sustituir el intérprete por .venv/bin/python.

       python -m venv .venv
       .venv\Scripts\python.exe -m pip install -r requirements.txt
       .venv\Scripts\python.exe -m pytest -q
       .venv\Scripts\python.exe src/verificar_instalacion.py

2. Si el motor está instalado fuera de la ruta detectada, definir MAPDL_EXECUTABLE con la ruta completa del ejecutable real. Para un servidor institucional, seguir la conexión autorizada por el docente. El lanzador suministrado abre una sesión **local**.
3. Ejecutar en la misma terminal:

       .venv\Scripts\python.exe src/correr_estudio.py

   Se ejecuta APDL M1, luego PyMAPDL M1–M3 y el postproceso. Si las tres mallas equilibran y los cambios M2–M3 cumplen, se ejecutan P11–P33 en M2. Si un umbral falla, revisar verificacion.csv y las causas antes de fijar una malla. Cada intento conserva su propia carpeta. El postproceso usa el intento más reciente de cada fase. Si se cambian entradas o se reinicia el estudio, mover las carpetas de intentos anteriores fuera de salidas para evitar combinar campañas.

4. Para revisar una fase, con el entorno Python seleccionado:

       python src/ejecutar_apdl_base.py
       python src/estudio.py --fase convergencia
       python src/postproceso.py

   Para repetir el barrido en la malla ya justificada, por ejemplo M2, ejecutar `python src/estudio.py --fase parametrico --malla M2` y repetir el postproceso. En ausencia de motor, `python src/postproceso.py` reproduce las referencias y figuras a partir de los registros incluidos.
5. Revisar el texto de resultados y conclusión de informe/main.tex con las cifras de la nueva campaña. La tabla y las figuras se regeneran automáticamente. En informe/ ejecutar pdflatex main.tex, bibtex main y dos veces pdflatex main.tex. También se puede compilar en Overleaf. Guardar el PDF de hasta tres páginas como E03_U3_Olivares_Perez.pdf.
6. Registrar revisión cruzada y contribuciones reales en BITACORA.md, confirmar el acceso del docente al repositorio y congelar las fuentes, el PDF y resultados en un commit. Registrar su URL y SHA completo en entrega.json del ZIP. Excluir .git, .venv, cachés, credenciales y binarios del motor. Mantener logs de texto y CSV. Extraer de nuevo y ejecutar `python verificar_entrega.py .` y las pruebas antes de enviar PDF y ZIP por Moodle.

## Entradas, salidas y criterios
- datos/modelo.json define la geometría y los materiales; mallas.csv y casos.csv fijan las discretizaciones y los nueve casos.
- La geometría, numeración, distribución tributaria y lanzadores originales proceden del ZIP docente. APDL usa malla_base.mac y PyMAPDL usa malla_2d.py. Los bloques mecánicos y la extracción están en apdl/modelo_base.mac y src/modelo.py.
- salidas/referencia_analitica.csv contiene únicamente Euler–Bernoulli. Las magnitudes firmadas se expresan en mm, N y MPa. La tabla de convergencia y el gráfico usan las mismas coordenadas y las mismas selecciones por material para todas las mallas.
- salidas/verificacion.csv registra prueba, magnitud, referencia, tolerancia y decisión. Equilibrio ≤0,1 %, cambio de flecha ≤2 % y de tensiones ≤5 %. La comparación M1 entre interfaces emplea 0,0001 %; el escalamiento a carga fija de referencia y mismo Ec, 0,001 %. Para referencia casi nula usar 1e-8 mm/MPa o 1e-5 N de diferencia absoluta. Las discrepancias de Euler–Bernoulli son descriptivas.
- Cada carpeta de ejecución identifica sus registros. El entorno Python de preparación está en requirements-lock.txt. Las versiones del laboratorio se guardan al iniciar el motor. El cuestionario y la microdefensa se entregan individualmente según las instrucciones de Moodle.

## Actualización 11-12-2026
Campaña APDL GUI: M1–M3 y P11–P33 completados. Evidencia en salidas/evidencia_apdl_20261211; los nueve TXT originales están en barrido_original. Ejecutar `python src/postproceso_apdl_gui.py` y `python src/sensibilidad_apdl_gui.py` para regenerar tablas, verificaciones y figuras APDL. El pipeline PyMAPDL original conserva sus fallos y no debe confundirse con esta campaña. El barrido APDL se reproduce desde apdl con barrido_apdl.mac o las macros individuales P11–P33; P32 se ejecutó individualmente. Pendiente: equivalencia y ejecución PyMAPDL, registro de contribuciones y commit final. Conservar logs nativos si están disponibles.
