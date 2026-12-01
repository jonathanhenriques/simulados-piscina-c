"""Opções compartilhadas entre o navegador e o terminal."""
import json


USUARIO = "exam"
SENHA = "exam"
SENHA_ANTERIOR = "exemm"
PADRAO = {
    "language": "pt",
    "theme": "system",
    "textSize": "normal",
    "offerSwitch": True,
    "cooldown": 0,
    "progressiveCooldown": False,
}
PAUSAS = (0, 15, 30, 60, 120)
PAUSA_MAXIMA = 300
GUIA = ("linha_de_onda", "duas_bordas", "trocar_extremos")
GUIA_MINUTOS = 10


def carregar(raiz):
    try:
        salvo = json.loads((raiz / "configuracoes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return dict(PADRAO)
    if not isinstance(salvo, dict):
        return dict(PADRAO)
    opcoes = dict(PADRAO)
    for chave, valores in {
        "language": ("pt", "en"),
        "theme": ("system", "light", "dark"),
        "textSize": ("normal", "large"),
        "offerSwitch": (True, False),
        "cooldown": PAUSAS,
        "progressiveCooldown": (True, False),
    }.items():
        valor = salvo.get(chave)
        if type(valor) is type(PADRAO[chave]) and valor in valores:
            opcoes[chave] = valor
    return opcoes


def salvar(raiz, opcoes):
    destino = raiz / "configuracoes.json"
    temporario = destino.with_suffix(".tmp")
    temporario.write_text(json.dumps(opcoes, ensure_ascii=False) + "\n", encoding="utf-8")
    temporario.replace(destino)
