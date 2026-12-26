"""Section title bars for the profile README.

Each title gets two static SVGs: a black bar with white text (shown in
GitHub's light theme) and a white bar with black text (dark theme).
Run: python tools/make_titles.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

TITLES = [
    ("01", "Master Control: Secure Control Plane for Autonomous Agents"),
    ("02", "Personal Assistant & Journal: Voice-First Workspace with a Multi-Agent Research Team"),
    ("03", "Operator & Executor: Autonomous Web Agent with Human Approval"),
    ("04", "Engineer & Builder Team: Sandboxed Multi-Agent Coding Team"),
    ("05", "GPU & CPU Performance Optimization for AI Workloads"),
    ("06", "Systolic-Array GEMM Hardware Accelerator"),
    ("07", "LLVM 20 Loop Vectorization Analyzer"),
    ("08", "Vision-Language-Action Robot: Pick-and-Place from Plain English"),
    ("09", "Design Lead & Team Co-Head · DD Robocon 2026 National Finals"),
    ("10", "Robotics Builds: Computer Vision, ROS 2 & CAD"),
    ("11", "About Me"),
    ("12", "Skills"),
    ("13", "Contact"),
]
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
THEMES = {"light": ("#0d1117", "#ffffff", "#8b949e"),  # bar, text, number
          "dark": ("#ffffff", "#0d1117", "#57606a")}

MAX_CHARS = 64  # longer titles wrap onto a second line


def wrap(text):
    if len(text) <= MAX_CHARS:
        return [text]
    words = text.split(" ")
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        if len(a) <= MAX_CHARS and len(b) <= MAX_CHARS:
            score = abs(len(a) - len(b))
            if best is None or score < best[0]:
                best = (score, [a, b])
    return best[1]


def svg(num, text, bar, fg, dim):
    lines = [escape(l) for l in wrap(text)]
    size = min(26, int(860 / (0.56 * max(len(l) for l in wrap(text)))))
    h = 64 + 36 * (len(lines) - 1)
    body = "".join(
        f"<text x='76' y='{42 + 36 * i}' font-family=\"{FONT}\" font-size='{size}' font-weight='700' fill='{fg}'>{l}</text>"
        for i, l in enumerate(lines))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='960' height='{h}' viewBox='0 0 960 {h}' role='img'>"
            f"<title>{num} · {escape(text)}</title>"
            f"<rect width='960' height='{h}' rx='8' fill='{bar}'/>"
            f"<text x='28' y='41' font-family=\"{MONO}\" font-size='20' font-weight='700' fill='{dim}'>{num}</text>"
            f"{body}</svg>\n")


LINKED = {f"{n:02d}" for n in range(1, 10)}  # these bars open the project's page on the website
BLACK, GOLD = "#0b0b0c", "#d4af37"


def fit(text, size, width):
    """Fewest lines that fit the width; Arial bold is about 0.57 em per letter."""
    lines = [""]
    for w in text.split(" "):
        new = (lines[-1] + " " + w).strip()
        if len(new) * size * 0.57 <= width or not lines[-1]:
            lines[-1] = new
        else:
            lines.append(w)
    return lines


def linked(num, text, tall):
    """Black on the left, shifting to gold on the right third, where the words say what a click opens. No arrow."""
    W, size = (480, 27) if tall else (960, 24)
    lines = fit(text, size, W - 96 if tall else 530)
    step, top = size + 9, 44
    th = top + step * (len(lines) - 1) + 28
    h = th + 72 if tall else max(96, th)
    first = top if tall else (h - step * (len(lines) - 1)) / 2 + size * 0.36
    t = lambda x, y, n, words, fill, f=FONT, w=700: f"<text x='{x}' y='{y:g}' font-family=\"{f}\" font-size='{n}' font-weight='{w}' fill='{fill}'>{escape(words)}</text>"
    body = t(24, first, 20, num, GOLD, MONO) + "".join(t(68, first + step * i, size, l, "#ffffff") for i, l in enumerate(lines))
    if tall:
        a, b = (th - 14) / h, (th + 14) / h
        grad = f"<linearGradient id='g' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{BLACK}'/><stop offset='{a:.3f}' stop-color='{BLACK}'/><stop offset='{b:.3f}' stop-color='{GOLD}'/><stop offset='1' stop-color='{GOLD}'/></linearGradient>"
        words = t(24, th + 51, 27, "Click for the detailed view", "#000000")
    else:
        grad = f"<linearGradient id='g'><stop offset='0' stop-color='{BLACK}'/><stop offset='.48' stop-color='{BLACK}'/><stop offset='.70' stop-color='{GOLD}'/><stop offset='1' stop-color='{GOLD}'/></linearGradient>"
        words = t(682, h / 2 - 5, 23, "Click for detailed view", "#000000") + t(682, h / 2 + 24, 21, "on my portfolio site", "#000000")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{h:g}' viewBox='0 0 {W} {h:g}' role='img'>"
            f"<title>{num} · {escape(text)}. Click for the detailed view on my portfolio site</title><defs>{grad}</defs>"
            f"<rect width='{W}' height='{h:g}' rx='8' fill='url(#g)'/>{body}{words}</svg>\n")


out = Path(__file__).resolve().parent.parent / "assets" / "titles"
out.mkdir(parents=True, exist_ok=True)
for num, text in TITLES:
    if num in LINKED:  # the same bar in light and dark mode
        (out / f"{num}-link.svg").write_text(linked(num, text, False))
        (out / f"{num}-link-tall.svg").write_text(linked(num, text, True))
    else:
        for theme, colors in THEMES.items():
            (out / f"{num}-{theme}.svg").write_text(svg(num, text, *colors))
