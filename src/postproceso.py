"""Verificación del último intento de cada fase y figuras reproducibles."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from malla_2d import crear_malla, fuerzas_superiores
from referencia import referencia, seccion

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'salidas'
FIG = ROOT/'informe'/'figures'
KEYS = ['u_c_mm','RAy_N','RBy_N','sx_m_MPa','sx_c_MPa']
UNITS = ['mm','N','N','MPa','MPa']
LIMITS = dict(u_c_mm=2, sx_m_MPa=5, sx_c_MPa=5)
ABS = dict(mm=1e-8,N=1e-5,MPa=1e-8)


def leer(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def guardar(path, cols, rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)


def ultimo(fase):
    dirs = sorted(OUT.glob(fase+'_*/'))
    return dirs[-1] if dirs else None


def resultados(fase):
    d = ultimo(fase)
    if d and (d/'resultados.csv').is_file():
        return leer(d/'resultados.csv')
    return []


def error(valor, base, unidad):
    if abs(base) <= ABS[unidad]:
        return abs(valor-base), unidad
    return 100*abs(valor-base)/abs(base), '%'


def graficar(conv, barrido, refs):
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes = plt.subplots(1,3,figsize=(8,2.65),layout='constrained')
    for ax,key,title in zip(axes,LIMITS,['Flecha (mm)','Madera (MPa)','Hormigón (MPa)']):
        rows = [r for r in conv if r['estado']=='ok']
        ax.set(xticks=[1,2,3],xticklabels=['M1','M2','M3'],xlim=(0.8,3.2),title=title)
        if rows:
            ax.plot([int(r['malla'][1:]) for r in rows],
                    [abs(float(r[key])) if key=='u_c_mm' else float(r[key]) for r in rows],'o-',color='#006e71')
        else:
            ax.set(yticks=[])
            ax.text(.5,.5,'Sin resultados\nMAPDL',ha='center',va='center',transform=ax.transAxes)
        ax.grid(axis='y',alpha=.2)
    fig.savefig(FIG/'convergencia.pdf')
    plt.close(fig)
    fig,axes = plt.subplots(1,2,figsize=(8,3.0),layout='constrained',sharey=True)
    for ax,data,title in zip(axes,[refs,barrido],['Referencia Euler–Bernoulli','PyMAPDL']):
        for ec,color in zip([24000,30000,36000],['#007773','#ae511f','#344f87']):
            group = sorted((r for r in data if float(r['Ec_MPa'])==ec and r.get('estado','ok')=='ok'),
                           key=lambda r:float(r['q_N_mm']))
            if group:
                ax.plot([float(r['q_N_mm']) for r in group],[abs(float(r['u_c_mm'])) for r in group],
                        'o-',color=color,label=f'{ec//1000} GPa')
        ax.set(title=title,xlabel='Carga lineal q (N/mm)',xticks=[6.4,8,9.6])
        ax.grid(alpha=.2)
        if ax.lines:
            ax.legend(fontsize=8)
        else:
            ax.text(.5,.5,'Sin resultados MAPDL',ha='center',transform=ax.transAxes)
    axes[0].set_ylabel('Flecha central |uᵧ| (mm)')
    fig.savefig(FIG/'sensibilidad.pdf')
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    p = json.loads((ROOT/'datos/modelo.json').read_text())
    casos = leer(ROOT/'datos/casos.csv')
    checks = []
    def check(caso,prueba,valor='',referencia='',tolerancia='',unidad='',cumple='sin evaluar',observacion=''):
        checks.append(dict(caso=caso,prueba=prueba,valor=valor,referencia=referencia,
                           tolerancia=tolerancia,unidad=unidad,cumple=cumple,observacion=observacion))

    def comparar(caso,prueba,valor,base,limite,unidad,nota=''):
        diferencia,u = error(valor,base,unidad)
        umbral = limite if u=='%' else ABS[unidad]
        cumple = diferencia <= umbral
        check(caso,prueba,diferencia,0,umbral,u,'sí' if cumple else 'no',nota)
        return cumple

    refs = []
    for r in casos:
        ec,q = float(r['Ec_MPa']),float(r['q_N_mm'])
        out = referencia(p,q,ec)
        out['u_c_mm'] = -out.pop('flecha_mm')
        refs.append(dict(**r,**seccion(p,ec),**out))
    guardar(OUT/'referencia_analitica.csv',refs[0].keys(),refs)
    conv = resultados('convergencia')
    mallas = leer(ROOT/'datos/mallas.csv')
    q,L = p['q_N_mm'],p['L_mm']
    for m in mallas:
        mesh = crear_malla(*(int(m[k]) for k in ['nx','nym','nyc']),L,p['hm_mm'],p['hc_mm'])
        fuerza = sum(v for _,v in fuerzas_superiores(mesh,q))
        check(m['malla'],'resultante de entrada',fuerza,-q*L,1e-5,'N',
              'sí' if abs(fuerza+q*L)<=1e-5 else 'no','Integración discreta antes de resolver')
    base = {r['malla']:r for r in conv if r['estado']=='ok'}
    equilibrio = {}
    def verificar_fila(r):
        nombre = r['caso']
        if r['estado']!='ok':
            check(nombre,'ejecución',observacion=r['error'])
            return False
        q,ec = float(r['q_N_mm']),float(r['Ec_MPa'])
        equilibrio = comparar(nombre,'equilibrio vertical',float(r['RAy_N'])+float(r['RBy_N']),q*L,.1,'N')
        eb = referencia(p,q,ec)
        eb['u_c_mm'] = -eb['flecha_mm']
        for k,u in zip(KEYS,UNITS):
            dif,ud = error(float(r[k]),eb[k],u)
            check(nombre,'discrepancia EB '+k,dif,0,'',ud,'descriptivo',f'Referencia analítica {eb[k]:.8g} {u}')
        return equilibrio
    for r in conv:
        equilibrio[r['malla']] = verificar_fila(r)
    transiciones = {}
    for antes,despues in [('M1','M2'),('M2','M3')]:
        for k,lim in LIMITS.items():
            name = antes+'-'+despues
            if antes in base and despues in base:
                transiciones[name,k] = comparar(name,k,float(base[antes][k]),float(base[despues][k]),lim,
                                                'mm' if k=='u_c_mm' else 'MPa','Denominador: malla fina')
            else:
                check(name,k,tolerancia=lim,unidad='%',observacion='Faltan resultados de malla')
    elegir = all(equilibrio.get(m) for m in ['M1','M2','M3']) and all(
        transiciones.get(('M2-M3',k)) for k in LIMITS)
    apdl = ultimo('apdl')
    apath = apdl/'resultados_apdl.json' if apdl else None
    for k,ak,u in zip(KEYS,['UMID','RAY','RBY','SXM','SXC'],UNITS):
        if apath and apath.exists() and 'M1' in base:
            comparar('M1','APDL/PyMAPDL '+k,float(base['M1'][k]),json.loads(apath.read_text())[ak],1e-4,u)
        else:
            check('M1','APDL/PyMAPDL '+k,tolerancia=.0001,unidad='%',observacion='Faltan salidas de una o ambas interfaces')
    barrido = resultados('parametrico')
    for r in barrido:
        verificar_fila(r)
    for ec in [24000,30000,36000]:
        group = [r for r in barrido if float(r['Ec_MPa'])==ec and r['estado']=='ok']
        central = next((r for r in group if float(r['q_N_mm'])==8),None)
        for r in group:
            if central and r!=central:
                for k,u in zip(KEYS,UNITS):
                    comparar(r['caso'],'linealidad '+k,float(r[k]),float(central[k])*float(r['q_N_mm'])/8,.001,u)
    if not barrido:
        for r in casos:
            check(r['caso'],'barrido',observacion='Sin ejecución del barrido en malla justificada')
    guardar(OUT/'verificacion.csv',checks[0].keys(),checks)
    filas = []
    tex = []
    for m in mallas:
        r = base.get(m['malla'],{})
        vals = [float(r[k]) if k in r else None for k in KEYS]
        filas.append(dict(**m,**{k:v for k,v in zip(KEYS,vals)}))
        tex.append(' & '.join([m['malla'],str(int(m['nx'])*(int(m['nym'])+int(m['nyc'])))]+
                              ['---' if v is None else f'{v:.4f}' for v in vals])+r' \\')
    guardar(OUT/'convergencia.csv',filas[0].keys(),filas)
    (ROOT/'informe'/'tabla.tex').write_text('\n'.join(tex),encoding='utf-8')
    decision = 'M2' if elegir else None
    (OUT/'seleccion.json').write_text(json.dumps({'malla':decision},indent=2))
    graficar(conv,barrido,refs)
    print('Malla para el barrido:',decision or 'sin justificar')
    return decision


if __name__=='__main__':
    main()
