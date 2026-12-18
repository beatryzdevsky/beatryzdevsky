"""Gera os SVGs do README. Edite os textos abaixo e rode: python profile/gerar.py"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
BG, CARD, LINE = "#0d0a10", "#15101a", "#33243b"
TEXT, MUTED = "#f5edf3", "#b3a1b1"
PINK, PURPLE, RED = "#ff5c9e", "#b48cff", "#ff6370"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"

TITLES = [
    ("sobre", "01", "whoami", "Sobre"),
    ("construo", "02", "ls ~/devsky/", "O que eu construo"),
    ("stack", "03", "cat stack.txt", "Tecnologias"),
    ("atividade", "04", "git log --stat", "Atividade"),
    ("contato", "05", "echo $CONTATO", "Contato"),
]

ABOUT = [
    ("nome", '"Beatryz Couto"'),
    ("trabalho", '"Dev de chatbots e IA na Devsky · ChatX"'),
    ("local", '"Minas Gerais, Brasil"'),
    ("faz", '["chatbots", "agentes de IA", "WhatsApp Flows"]'),
    ("também", '["IA de voz", "integrações", "automações"]'),
]
BIO = "// se dá pra conversar pelo WhatsApp, dá pra automatizar"

CARDS = [
    ("agentes", "ia · whatsapp", "Agentes de IA", PINK,
     ["Atendentes virtuais no WhatsApp que", "entendem, consultam e transferem."],
     ["ChatX", "Prompts", "Funções"]),
    ("flows", "meta · formulários", "WhatsApp Flows", PURPLE,
     ["Telas nativas dentro do WhatsApp para", "cadastros, agendamentos e pedidos."],
     ["Flow JSON", "Meta", "Endpoints"]),
    ("voz", "voz · ia", "IA de voz", RED,
     ["Atendimento por voz com IA, do", "roteiro da conversa à integração."],
     ["Voz", "IA", "APIs"]),
    ("integracoes", "apis · webhooks", "Integrações", PINK,
     ["Bots conversando com sistemas de", "clientes por API, webhook e n8n."],
     ["HTTP", "n8n", "JavaScript"]),
    ("automacoes", "claude code · equipe", "Automações da equipe", PURPLE,
     ["Kanban, changelog e relatórios que", "se atualizam sozinhos a cada entrega."],
     ["Python", "GitHub", "Claude"]),
    ("apresentacoes", "html · clientes", "Simulações e aulas", RED,
     ["Protótipos navegáveis, simulações do", "atendimento e aulas em HTML."],
     ["HTML", "CSS", "JavaScript"]),
]


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{escape(label)}">'
        "<style>.c{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
        "@media(prefers-reduced-motion:reduce){.c{animation:none}}</style>"
        f"{body}</svg>\n"
    )


def text(x, y, value, size, fill, font=MONO, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{escape(value)}</text>')


def title(number, command, label):
    prompt = (
        f'<text x="24" y="31" font-family="{MONO}" font-size="17" xml:space="preserve">'
        f'<tspan fill="{PURPLE}">{number} </tspan>'
        f'<tspan fill="{PINK}">bea@devsky</tspan><tspan fill="{MUTED}">:~$ </tspan>'
        f'<tspan fill="{TEXT}" font-weight="700">{escape(command)} </tspan>'
        f'<tspan class="c" fill="{PINK}">▋</tspan></text>'
    )
    tag = text(856, 31, f"# {label.lower()}", 15, MUTED, extra='text-anchor="end"')
    frame = f'<rect x=".5" y=".5" width="879" height="49" rx="8" fill="{BG}" stroke="{LINE}"/>'
    return svg(880, 50, f"{number} / {label}", frame + prompt + tag)


def dots():
    return "".join(f'<circle cx="{24 + i * 20}" cy="21" r="6" fill="{color}"/>'
                   for i, color in enumerate((RED, PINK, PURPLE)))


def about():
    rows = "".join(
        f'<text x="32" y="{114 + i * 32}" font-family="{MONO}" font-size="18" xml:space="preserve">'
        f'<tspan fill="{PURPLE}">  {escape(key)}</tspan><tspan fill="{MUTED}">: </tspan>'
        f'<tspan fill="{TEXT}">{escape(value)}</tspan><tspan fill="{MUTED}">,</tspan></text>'
        for i, (key, value) in enumerate(ABOUT)
    )
    opening = (f'<text x="32" y="82" font-family="{MONO}" font-size="18" xml:space="preserve">'
               f'<tspan fill="{PINK}">const</tspan><tspan fill="{TEXT}"> bea = {{</tspan></text>')
    body = (
        f'<rect x=".5" y=".5" width="879" height="329" rx="10" fill="{CARD}" stroke="{LINE}"/>'
        f'<path d="M1 42H879" stroke="{LINE}"/>{dots()}'
        + text(440, 27, "bea.js", 14, MUTED, extra='text-anchor="middle"')
        + opening + rows
        + text(32, 274, "}", 18, TEXT)
        + text(32, 308, BIO, 17, PINK)
    )
    return svg(880, 330, "Sobre Beatryz Couto: dev de chatbots e IA na Devsky, ChatX", body)


def chip(x, label, color):
    width = round(len(label) * 8.5 + 22)
    box = f'<rect x="{x}" y="152" width="{width}" height="27" rx="6" fill="{BG}" stroke="{LINE}"/>'
    return width, box + text(x + width / 2, 170, label, 14, color, extra='text-anchor="middle"')


def card(tag, name, color, lines, techs):
    chips, x = "", 24
    for tech in techs:
        width, shape = chip(x, tech, color)
        chips += shape
        x += width + 8
    body = (
        f'<rect x=".5" y=".5" width="429" height="199" rx="10" fill="{CARD}" stroke="{LINE}"/>'
        f'<rect x="1" y="1" width="4" height="197" rx="2" fill="{color}"/>'
        + text(24, 36, tag, 14, color)
        + text(24, 70, name, 25, TEXT, SANS, 700)
        + "".join(text(24, 102 + i * 24, line, 17, MUTED, SANS) for i, line in enumerate(lines))
        + chips
    )
    return svg(430, 200, f"{name}: {' '.join(lines)}", body)


def footer():
    body = (
        f'<rect x=".5" y=".5" width="879" height="59" rx="8" fill="{BG}" stroke="{LINE}"/>'
        f'<text x="440" y="36" font-family="{MONO}" font-size="16" text-anchor="middle" xml:space="preserve">'
        f'<tspan fill="{MUTED}">bea@devsky:~$ </tspan><tspan fill="{TEXT}">exit </tspan>'
        f'<tspan fill="{PINK}">// obrigada pela visita ♥</tspan></text>'
    )
    return svg(880, 60, "Obrigada pela visita", body)


def main():
    files = {
        **{f"titulo-{slug}.svg": title(num, cmd, label) for slug, num, cmd, label in TITLES},
        **{f"card-{slug}.svg": card(*rest) for slug, *rest in CARDS},
        "sobre.svg": about(),
        "rodape.svg": footer(),
    }
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
