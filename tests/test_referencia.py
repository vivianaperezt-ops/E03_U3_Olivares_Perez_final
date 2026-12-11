import json
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from referencia import referencia, seccion
p = json.loads((ROOT/'datos/modelo.json').read_text())


def test_seccion_base():
    s = seccion(p,30000)
    assert s['ybar_mm']==pytest.approx(250)
    assert s['D_N_mm2']==pytest.approx(1.70e13)


def test_material_unico():
    s = seccion(p,p['Em_MPa'])
    assert s['ybar_mm']==pytest.approx(200)
    assert s['D_N_mm2']==pytest.approx(10000*200*400**3/12)


def test_equilibrio_y_signos():
    r = referencia(p,8,30000)
    assert r['RAy_N']==r['RBy_N']==20000
    assert r['sx_m_MPa']==pytest.approx(25/17)
    assert r['sx_c_MPa']==pytest.approx(-75/17)
    assert r['flecha_mm']==pytest.approx(3.82965686)
