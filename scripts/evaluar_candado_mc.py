#!/usr/bin/env python3
"""Evaluador del candado Monte Carlo (G_MC) sobre una corrida real U7.

Lee RESULT json + recibo + ledger CEB de una corrida estándar y emite el
veredicto G_MC = M ∧ V ∧ C ∧ P según docs/ESPECIFICACION_CANDADO_MONTE_CARLO.md.
Umbrales usados: eps_95 = 0.01 (1 punto porcentual al 95 %), N_min = 9604
(caso Bernoulli, peor escenario). Uso:
  python3 evaluar_candado_mc.py RESULT.json RECIBO.json LEDGER.jsonl
"""
import json
import math
import sys

EPS_95 = 0.01
N_MIN = 9604


def margen_bernoulli_peor_caso(n: int) -> float:
    return 1.96 * 0.5 / math.sqrt(n) if n > 0 else float("inf")


def main() -> int:
    result_path, receipt_path, ledger_path = sys.argv[1:4]
    d = json.load(open(result_path, encoding="utf-8"))
    r = json.load(open(receipt_path, encoding="utf-8"))
    ledger_text = open(ledger_path, encoding="utf-8").read()

    audit = (d.get("motor") or {}).get("monte_carlo_audit") or {}
    calls = audit.get("calls") or []
    total = int(audit.get("total_simulations") or 0)
    converged = int(audit.get("converged_calls") or 0)

    # M: MC activado y obligatorio (--no-mc bloqueado en corridas estándar).
    m = bool(d.get("monte_carlo") is True or (d.get("motor") or {}).get("monte_carlo") is True
             or r.get("monte_carlo") is True)

    # V: métricas presentes y numéricamente válidas.
    v_presencia = len(calls) > 0 and all(
        isinstance(c.get("simulations"), int) and c["simulations"] > 0
        and math.isfinite(c["simulations"]) for c in calls)
    # Métricas de precisión (SE / IC) emitidas por el motor: hoy no existen.
    dump = json.dumps(d)
    v_precision = any(k in dump for k in ("error_estandar", "se_N", "intervalo_confianza", "IC_95"))
    v = bool(v_presencia and v_precision)

    # C: convergencia según el criterio propio del motor.
    c = bool(calls) and converged == len(calls) and audit.get("status") == "EXECUTED"

    # P: precisión mínima (lectura computable: Bernoulli peor caso).
    margenes = {c_["observation_id"]: round(margen_bernoulli_peor_caso(c_["simulations"]), 4)
                for c_ in calls}
    p_por_llamada = bool(margenes) and all(v_ <= EPS_95 for v_ in margenes.values())
    p_total = margen_bernoulli_peor_caso(total) <= EPS_95
    p = bool(p_por_llamada)  # el candado se aplica por estimación, no al total

    # Bloques: medias por bloque no emitidas.
    bloques_evaluable = "medias_por_bloque" in dump or "block_means" in dump

    # Cadena de salida.
    cadena = {
        "RESULT_json_auditoria_completa": bool(audit),
        "CEB_ledger_referencia_clave": "monte_carlo_audit" in ledger_text,
        "CEB_ledger_valores_auditoria": "total_simulations" in ledger_text,
        "recibo_auditoria_completa": "monte_carlo_audit" in json.dumps(r),
        "recibo_bandera_mc": r.get("monte_carlo") is True,
    }

    g = bool(m and v and c and p)
    si = d.get("salida_interpretable") or {}
    h1 = (si.get("H1") or {}).get("familia") or (d.get("H1") or {}).get("family")
    h2 = (si.get("H2") or {}).get("familia") or (d.get("H2") or {}).get("family")
    verdict = {
        "caso": "MC_LOCK_PRUEBA_U7_20261202",
        "entrada": "casos/fabrica/cola/CAL_F001_01_NAPOLEON/entrada.json",
        "recibo_status": r.get("status"),
        "H1": h1,
        "H2": h2,
        "M_mc_activo_obligatorio": m,
        "V_metricas_presentes": v_presencia,
        "V_metricas_precision_SE_IC_emitidas": v_precision,
        "V": v,
        "C_convergencia_criterio_motor": c,
        "C_llamadas_convergidas": f"{converged}/{len(calls)}",
        "P_margen_95_por_llamada_Bernoulli_peor_caso": margenes,
        "P_margen_95_total_N": round(margen_bernoulli_peor_caso(total), 4),
        "P_total_simulaciones": total,
        "P_N_min_1pp_95": N_MIN,
        "P_por_llamada": p_por_llamada,
        "P_total": p_total,
        "P": p,
        "bloques_medias_emitidas": bloques_evaluable,
        "cadena_salida": cadena,
        "G_MC": 1 if g else 0,
        "R_valido": "R_motor" if g else "VACIO (G_MC=0)",
        "nota": ("El candado no puede operar como compuerta sobre la salida "
                 "actual: el motor no emite SE/IC ni medias por bloque. "
                 "Convergencia del motor (9/9) no es precision del candado."),
    }
    print(json.dumps(verdict, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
