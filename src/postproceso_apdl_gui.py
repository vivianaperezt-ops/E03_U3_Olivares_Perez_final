"""Postproceso de evidencia APDL GUI; no convierte resultados en PyMAPDL."""
import csv,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'salidas'/'evidencia_apdl_20261211'
rows=list(csv.DictReader((OUT/'resultados.csv').open()))
keys=['u_c_mm','sx_m_MPa','sx_c_MPa']
checks=[]
for r in rows:
 e=100*abs(float(r['RAy_N'])+float(r['RBy_N'])-40000)/40000
 checks.append([r['malla'],'equilibrio',e,.1,e<=.1])
for a,b in zip(rows,rows[1:]):
 for k,lim in zip(keys,[2,5,5]):
  e=100*abs(float(b[k])-float(a[k]))/abs(float(b[k]))
  checks.append([a['malla']+'-'+b['malla'],k,e,lim,e<=lim])
with (OUT/'verificacion_apdl.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['caso','variable','error_pct','limite_pct','cumple']);w.writerows(checks)
(OUT/'seleccion_apdl.json').write_text(json.dumps({'malla':'M2' if all(r[-1] for r in checks if r[0]!='M1-M2') else None,'interfaz':'APDL GUI'},indent=2))
fig,axes=plt.subplots(1,3,figsize=(8,2.65),layout='constrained')
for ax,k,t in zip(axes,keys,['Flecha |uy| (mm)','Madera (MPa)','Hormigón (MPa)']):
 ax.plot([r['malla'] for r in rows],[abs(float(r[k])) if k=='u_c_mm' else float(r[k]) for r in rows],'o-',label='APDL',color='#006e71');ax.set_title(t,fontsize=10);ax.grid(alpha=.25);ax.ticklabel_format(axis='y',style='plain',useOffset=False)
fig.savefig(ROOT/'informe'/'figures'/'convergencia.pdf');plt.close(fig)
lines=[]
for r in rows:
 lines.append(' & '.join([r['malla'],r['nelem']]+[f"{float(r[k]):.4f}" for k in ['u_c_mm','RAy_N','RBy_N','sx_m_MPa','sx_c_MPa']])+r' \\')
(ROOT/'informe'/'tabla.tex').write_text('\n'.join(lines)+'\n')
