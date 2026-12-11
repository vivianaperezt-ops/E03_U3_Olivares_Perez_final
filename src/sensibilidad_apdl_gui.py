"""Reproduce el barrido APDL GUI desde los TXT originales; no ejecuta PyMAPDL."""
import csv,json,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from referencia import referencia
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'salidas/evidencia_apdl_20261211'
p=json.loads((ROOT/'datos/modelo.json').read_text())
rows=[]
keys=['u_c_mm','RAy_N','RBy_N','sx_m_MPa','sx_c_MPa']
for c in csv.DictReader((ROOT/'datos/casos.csv').open()):
    name=c['caso']; q,ec,*vals=map(float,(OUT/'barrido_original'/f'{name}_resultado.txt').read_text().split())
    assert q==float(c['q_N_mm']) and ec==float(c['Ec_MPa']) and len(vals)==5 and all(map(math.isfinite,vals))
    rows.append(dict(caso=name,malla='M2',interfaz='APDL GUI',q_N_mm=q,Ec_MPa=ec,**dict(zip(keys,vals))))
with (OUT/'sensibilidad_apdl.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
checks=[]
for r in rows:
    q,ec=r['q_N_mm'],r['Ec_MPa']; load=q*p['L_mm']; e=100*abs(r['RAy_N']+r['RBy_N']-load)/load
    checks.append([r['caso'],'equilibrio',e,.1,e<=.1])
    base=next(x for x in rows if x['q_N_mm']==8 and x['Ec_MPa']==ec)
    for k in keys:
        target=base[k]*q/8; e=100*abs(r[k]-target)/abs(target)
        checks.append([r['caso'],'proporcionalidad_'+k,e,.001,e<=.001])
with (OUT/'verificacion_sensibilidad.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['caso','prueba','error_pct','limite_pct','cumple']);w.writerows(checks)
fig,axes=plt.subplots(1,2,figsize=(8,2.6),layout='constrained',sharey=True)
for ec in [24000,30000,36000]:
    subset=[r for r in rows if r['Ec_MPa']==ec];qs=[r['q_N_mm'] for r in subset]
    axes[0].plot(qs,[referencia(p,q,ec)['flecha_mm'] for q in qs],'o-',label=f'{ec/1000:g} GPa')
    axes[1].plot(qs,[abs(r['u_c_mm']) for r in subset],'o-',label=f'{ec/1000:g} GPa')
for ax,t in zip(axes,['Euler–Bernoulli','ANSYS APDL (M2)']):
    ax.set_title(t);ax.set_xlabel('q (N/mm)');ax.set_xticks([6.4,8,9.6]);ax.grid(alpha=.25);ax.legend(fontsize=8)
axes[0].set_ylabel('Flecha central |uy| (mm)')
fig.savefig(ROOT/'informe/figures/sensibilidad.pdf');plt.close(fig)
print('Casos:',len(rows),'Pruebas:',len(checks),'Cumplen:',sum(x[-1] for x in checks),'Máximo error equilibrio:',max(x[2] for x in checks if x[1]=='equilibrio'))
