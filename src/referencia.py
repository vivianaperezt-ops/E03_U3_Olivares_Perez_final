"""Referencia de Euler–Bernoulli. Todas las longitudes están en mm."""
def seccion(p, Ec):
    b, hm, hc, Em = (p[k] for k in ('b_mm','hm_mm','hc_mm','Em_MPa'))
    capas = [(Em, hm, hm/2), (Ec, hc, hm + hc/2)]
    eje = sum(E*b*h*y for E,h,y in capas) / sum(E*b*h for E,h,y in capas)
    D = sum(E*(b*h**3/12 + b*h*(y-eje)**2) for E,h,y in capas)
    return {'ybar_mm': eje, 'D_N_mm2': D}


def referencia(p, q, Ec):
    L, hm, hc = (p[k] for k in ('L_mm','hm_mm','hc_mm'))
    s = seccion(p, Ec)
    curvatura = q*L**2/(8*s['D_N_mm2'])
    return dict(flecha_mm=5*q*L**4/(384*s['D_N_mm2']), RAy_N=q*L/2,
                RBy_N=q*L/2, sx_m_MPa=p['Em_MPa']*curvatura*(s['ybar_mm']-hm/2),
                sx_c_MPa=Ec*curvatura*(s['ybar_mm']-hm-hc/2))
