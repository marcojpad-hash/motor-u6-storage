import importlib.util
from pathlib import Path

import pytest


MOTOR_ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CONF = load_module("confianza_apuesta_regresion", MOTOR_ROOT / "u7" / "confianza_apuesta_u7.py")
P021 = load_module("predictibilidad_set_021_regresion", MOTOR_ROOT / "motor" / "predictibilidad_set_021.py")
GEO = load_module(
    "convergencia_multinivel_regresion",
    MOTOR_ROOT / "motor" / "geometria_multicapa" / "v153_convergencia_multinivel_v0_3.py",
)
STINK = load_module("stinkbox_transport_regresion", MOTOR_ROOT / "motor" / "stinkbox_transport_v0_2.py")


def _confidence_fixture():
    return {
        "case_id": "SYNTH_COCINA_ABAJO",
        "cierre_final": {
            "criterios_grado": {"separacion": 1.0, "H1_en_banda": False},
            "apuesta": {"familia_apostada": "H1", "frente_a": "H2", "margen": 1.0},
            "prueba_acero": {},
            "n_objeciones": 0,
            "objeciones": [],
            "grado": "AJUSTADA",
        },
        "salida_interpretable": {
            "grado_inverso_set": "SET_EXPLICA_TODOS_LOS_CORTES",
            "mezcla": {"lectura": "H1_DOMINANTE"},
            "H1": {"predictibilidad_estructural_pct": 50},
        },
        "predictor": {"lateral_signal_registry": []},
        "cierre_guardianes": {},
        "decimo_hombre_esteroides": {"contador_supervivencia": {"H1": 1}, "ataques": []},
        "efectividad_corte_retenido": {"tops_t1": []},
        "hipotesis_necesarias_suficientes": {"miembros": []},
        "predictibilidad_021": {"predictibilidad": {"base_pp": 40, "techo_pp": 60}},
    }


def test_confianza_recupera_cocina_anidada_y_no_iterar_no_aplica():
    fila = {
        "inverso": {"acero_inverso_vs_eje": "NO_APLICA"},
        "donde_esta_abajo": "ARRIBA_EN_TABLERO_PERO_FUERA_DEL_TOP5_020",
    }
    d = _confidence_fixture()
    d["lo_que_se_cocina_abajo"] = "NO_APLICA"
    d["movimiento_de_fondo"] = {"lo_que_se_cocina_abajo": [fila]}

    assert CONF._obtener_cocina_abajo(d) == [fila]
    out = CONF.calc(d)
    assert out["detalle"]["B6"]["n_emergentes"] == 1
    assert out["detalle"]["B6"]["frac_no_compite"] == 1.0


def test_confianza_ignora_filas_no_diccionario_y_normaliza_ausencia():
    assert CONF._obtener_cocina_abajo({"lo_que_se_cocina_abajo": "NO_APLICA"}) == []
    assert CONF._obtener_cocina_abajo({
        "lo_que_se_cocina_abajo": ["NO_APLICA", {"familia": "F1"}]
    }) == [{"familia": "F1"}]
    assert CONF._obtener_cocina_abajo(None) == []


def test_predictibilidad_conserva_traza_de_familia_de_banda_ausente():
    inv = {
        "H1": {
            "_expl": {("C1", "P", "token_a")},
            "cortes_explicados": ["C1"],
            "cortes": [{"corte": "C1", "masa_explicada": 1.0}],
            "acero_inverso_vs_eje": "ES_EL_EJE",
        },
        "H2": {
            "_expl": {("C2", "P", "token_b")},
            "cortes_explicados": ["C2"],
            "cortes": [{"corte": "C2", "masa_explicada": 1.0}],
            "acero_inverso_vs_eje": "REDUNDANTE_CON_EJE",
        },
    }
    pesos = {("C1", "P", "token_a"): 1.0, ("C2", "P", "token_b"): 1.0}
    original = P021.paso_inverso
    P021.paso_inverso = lambda case, cands, patterns, eje: (inv, ["C1", "C2"], pesos)
    try:
        result = {
            "predictor": {
                "candidates": [
                    {"family": "H1", "rank_fusion": 2.0},
                    {"family": "H2", "rank_fusion": 1.0},
                ]
            },
            "cierre_final": {
                "H1": "H1",
                "banda_casi_igualdad": {
                    "grupos_casi_igualdad": [{
                        "miembros_orden_rank_fusion": ["H1", "FAM_OUT_OF_TOP10", "H2"],
                        "orden_final": ["H1", "FAM_OUT_OF_TOP10", "H2"],
                    }]
                },
            },
        }
        out, _ = P021.set_necesario_suficiente(result, {"cuts": []}, {}, {})
    finally:
        P021.paso_inverso = original

    assert out["status"] == "CALCULADO"
    assert out["familias_banda_ausentes_de_candidatas"] == ["FAM_OUT_OF_TOP10"]
    assert [m["familia"] for m in out["miembros"]] == ["H1", "H2"]


def test_tusi_ambos_calculos_reciben_los_mismos_pasos_validos():
    da = [0.20, None, float("nan"), -0.15]
    db = [-0.20, 0.30, 0.40, 0.15]
    a, b = GEO.normalizar_serie_tusi(da, db)

    assert a == pytest.approx([0.20, -0.15])
    assert b == pytest.approx([-0.20, 0.15])
    agregado = GEO.tusi_aggregate_motor(da, db)
    local = GEO.tusi_local_coupling(da, db)
    assert agregado["tusi"] == pytest.approx(1.0)
    assert local["mean_local_index"] == pytest.approx(1.0)


def test_tusi_valida_longitud_politica_y_valores_no_finitos():
    with pytest.raises(ValueError, match="misma longitud"):
        GEO.normalizar_serie_tusi([0.1], [0.1, 0.2])
    with pytest.raises(ValueError, match="Política"):
        GEO.normalizar_serie_tusi([0.1], [0.2], politica="otra")
    with pytest.raises(ValueError, match="infinitos"):
        GEO.normalizar_serie_tusi([float("inf")], [0.2])
    a, b = GEO.normalizar_serie_tusi([None], [0.3], politica="cero_en_none")
    assert a == [0.0] and b == [0.3]


def test_stinkbox_no_devuelve_ruta_si_no_se_creo_el_vault(tmp_path, monkeypatch):
    # El repositorio incluye tokens descubiertos persistentes; aislarlos para
    # probar el caso realmente vacío sin escribir un vault por ese store.
    monkeypatch.setattr(STINK, "__file__", str(tmp_path / "stinkbox_transport_v0_2.py"))
    patterns = tmp_path / "patterns.json"
    patterns.write_text("{}", encoding="utf-8")
    root = tmp_path / "vaults"
    out = STINK.capture_and_transport(
        case_id="CASE_NOOP",
        root=root,
        motor_output={"cuts": [], "R732": {}, "predictor": {}},
        lateral_features={},
        patterns_path=patterns,
        caldero_neighbor_store_root=tmp_path / "neighbors",
        input_sha=None,
    )

    assert out["vault_path"] is None
    assert out["persisted"] is False
    assert out["exists"] is False
    assert out["noop"] is True
    assert not (root / "stinkbox_CASE_NOOP.json").exists()


def test_stinkbox_conserva_ruta_si_el_archivo_ya_existe(tmp_path):
    patterns = tmp_path / "patterns.json"
    patterns.write_text("{}", encoding="utf-8")
    root = tmp_path / "vaults"
    box = STINK.StinkBox("CASE_EXIST", root)
    box.archive_tokens(cut_id="C1", tokens=["alpha"], source="test")

    out = STINK.capture_and_transport(
        case_id="CASE_EXIST",
        root=root,
        motor_output={"cuts": [], "R732": {}, "predictor": {}},
        lateral_features={},
        patterns_path=patterns,
        caldero_neighbor_store_root=tmp_path / "neighbors",
        input_sha=None,
    )

    assert out["vault_path"] == str(root / "stinkbox_CASE_EXIST.json")
    assert out["persisted"] is True
    assert out["exists"] is True
    assert out["noop"] is False
