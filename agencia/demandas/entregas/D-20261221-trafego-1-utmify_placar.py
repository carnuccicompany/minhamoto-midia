"""Leitura diária da UTMify -> placar só em %. Sem chave no código: o proxy da sessão põe a credencial.
Valores brutos (centavos) ficam só na memória do processo; nunca imprimir, gravar ou commitar."""
import os, time, json, datetime, requests
HOST = "https://query-api.utmify.com.br"
def chamar(dash, de, ate, post=requests.post, dormir=time.sleep):
    url = f"{HOST}/public-api/v1/dashboards/{dash}/summary"
    for tent in range(4):
        r = post(url, json={"from": de, "to": ate}, headers={"x-api-key": "injetada-pelo-proxy"}, timeout=30)
        if r.status_code == 200: return {"ok": True, "j": r.json()}
        cod = (r.json() if r.content else {}).get("code") or (r.json().get("error") if r.content else None)
        if r.status_code == 429 and cod == "DAILY_QUOTA_EXCEEDED": return {"ok": False, "motivo": cod}
        if r.status_code == 429 and tent < 3:
            dormir(min(int(r.headers.get("Retry-After", 15)), 60) if cod != "RATE_LIMIT_UNAVAILABLE" else 5 * (tent + 1)); continue
        return {"ok": False, "motivo": cod or f"HTTP_{r.status_code}"}
    return {"ok": False, "motivo": "429_sem_recuperar"}
def pct(num, den):
    return None if not den else round(100 * num / den, 1)
def placar(lucro_c, gasto_c, pedidos, meta_lucro_dia_c, teto_cpv_c, dias):
    """lucro_c/gasto_c em centavos da janela; meta e teto vêm do privado/segredo, nunca do repositório."""
    return {"lucro_pct_meta": pct(lucro_c / dias, meta_lucro_dia_c),
            "cpv_pct_teto": pct(gasto_c / pedidos, teto_cpv_c) if pedidos else None,
            "vendas_ge_5": pedidos >= 5}
