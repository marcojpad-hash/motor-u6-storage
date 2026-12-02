"""Suite unitaria del candado Monte Carlo adaptativo.

Ejecutar en el entorno del repositorio:
pytest -q --ignore=tests/test_traductor_v24.py tests/test_candado_monte_carlo.py
"""
import importlib.util
import math
import random
import statistics
import sys
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "motor" / "motor" / "MOTOR_V15_3_NATIVO_V0_9_UNICO.py"
SPEC = importlib.util.spec_from_file_location("u6_native_mc_lock_test", MODULE_PATH)
NATIVE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = NATIVE
SPEC.loader.exec_module(NATIVE)


def _good_metrics():
    return {
        "n_simulaciones_usadas": 200,
        "media_p_azar": 0.5,
        "sigma_muestral_final": 0.02,
        "error_estandar_final": 0.001,
        "precision_margen_95": 0.00196,
        "intervalo_confianza_95": {"inferior": 0.49804, "superior": 0.50196, "margen": 0.00196},
        "medias_por_bloque": [{"bloque": 1, "simulaciones": 100, "media": 0.5},
                              {"bloque": 2, "simulaciones": 100, "media": 0.5}],
        "delta_ultimos_bloques": 0.0,
        "convergencia_alcanzada": True,
    }


def _random_block(sigma, epsilon, min_n, max_n, batch):
    values = [random.uniform(0.49, 0.51) for _ in range(min_n)]
    return {
        "n_simulaciones_usadas": len(values),
        "media_p_azar": statistics.mean(values),
        "sigma_muestral_final": statistics.pstdev(values),
        "error_estandar_final": statistics.pstdev(values) / math.sqrt(len(values)),
        "sigma_estimada_inicial": sigma,
        "convergencia_alcanzada": False,
    }


def test_01_monte_carlo_off_is_rejected():
    entry = NATIVE._mc_audit_entry("OFF", False, None)
    assert entry["status"] == "DISABLED"
    assert entry["g_mc"] is False


def test_02_missing_metrics_are_rejected():
    entry = NATIVE._mc_audit_entry("MISSING", True, None)
    assert entry["status"] == "NO_METRICS_RETURNED"
    assert entry["g_mc"] is False


def test_03_nan_and_infinity_are_rejected():
    for value in (float("nan"), float("inf"), float("-inf")):
        metrics = _good_metrics()
        metrics["error_estandar_final"] = value
        assert not NATIVE._mc_metrics_valid(metrics)


def test_04_fewer_than_two_blocks_are_rejected():
    metrics = _good_metrics()
    metrics["n_simulaciones_usadas"] = 100
    metrics["medias_por_bloque"] = metrics["medias_por_bloque"][:1]
    assert not NATIVE._mc_metrics_valid(metrics)


def test_05_standard_error_above_threshold_is_rejected():
    metrics = _good_metrics()
    metrics["error_estandar_final"] = 0.006
    metrics["precision_margen_95"] = 1.96 * 0.006
    metrics["intervalo_confianza_95"] = {
        "inferior": 0.5 - 1.96 * 0.006,
        "superior": 0.5 + 1.96 * 0.006,
        "margen": 1.96 * 0.006,
    }
    assert NATIVE._mc_metrics_valid(metrics)
    assert not NATIVE._mc_lock_passes(metrics)


def test_06_nonconvergence_at_ceiling_is_rejected():
    calls = {"n": 0}

    def alternating_blocks(sigma, epsilon, min_n, max_n, batch):
        calls["n"] += 1
        return {
            "n_simulaciones_usadas": min_n,
            "media_p_azar": 0.4 if calls["n"] % 2 else 0.6,
            "sigma_muestral_final": 0.01,
            "error_estandar_final": 0.001,
            "sigma_estimada_inicial": sigma,
            "convergencia_alcanzada": False,
        }

    metrics = NATIVE._mc_adaptive_by_blocks(alternating_blocks, 0.2)
    assert metrics["n_simulaciones_usadas"] == NATIVE.MC_MAX_SIMULATIONS
    assert metrics["convergencia_alcanzada"] is False
    assert metrics["stop_reason"] == "TECHO_9604_ALCANZADO"
    assert not NATIVE._mc_lock_passes(metrics)


def test_07_all_conditions_accept():
    assert NATIVE._mc_lock_passes(_good_metrics())


def test_08_seed_change_is_reproducible():
    def run(seed):
        random.seed(seed)
        return NATIVE._mc_adaptive_by_blocks(_random_block, 0.2)

    first_a = run(20261202)
    second_a = run(20261202)
    first_b = run(20261203)
    second_b = run(20261203)
    assert first_a == second_a
    assert first_b == second_b
    assert first_a["media_p_azar"] != first_b["media_p_azar"]
