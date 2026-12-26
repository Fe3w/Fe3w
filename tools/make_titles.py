"""Section title bars for the profile README.

Each title gets two static SVGs: a black bar with white text (shown in
GitHub's light theme) and a white bar with black text (dark theme).
Run: python tools/make_titles.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

TITLES = [
    ("01", "Personal Assistant & Journal: Voice-First AI Workspace with a Research Agent Team"),
    ("02", "GPU & CPU Performance Optimization for AI Workloads"),
    ("03", "Systolic-Array GEMM Hardware Accelerator"),
    ("04", "LLVM 20 Loop Vectorization Analyzer"),
    ("05", "Vision-Language-Action Robot: Pick-and-Place from Plain English"),
    ("06", "Design Lead & Team Co-Head · DD Robocon 2026 National Finals"),
    ("07", "Robotics Builds: Computer Vision, ROS 2 & CAD"),
    ("08", "About Me"),
    ("09", "Skills"),
    ("10", "Contact"),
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


LINKED = {"01", "02", "03", "04", "05", "06"}  # these bars open the project's page on the website
BLUE = "#1d4ed8"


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


def linked(num, text, bar, fg, dim, tall):
    """Title on the left, on the right third a panel that says where a click leads. On phones the panel is below."""
    W, size = (480, 27) if tall else (960, 24)
    lines = fit(text, size, W - 96 if tall else 548)
    step, top = size + 9, 44
    th = top + step * (len(lines) - 1) + 28
    h = th + 66 if tall else max(96, th)
    first = top if tall else (h - step * (len(lines) - 1)) / 2 + size * 0.36
    t = lambda x, y, n, words, fill=fg, f=FONT, w=700: f"<text x='{x}' y='{y:g}' font-family=\"{f}\" font-size='{n}' font-weight='{w}' fill='{fill}'>{escape(words)}</text>"
    body = t(24, first, 20, num, dim, MONO) + "".join(t(68, first + step * i, size, l) for i, l in enumerate(lines))
    if tall:
        panel = f"M0 {th}H{W}V{h - 8}a8 8 0 0 1 -8 8H8a8 8 0 0 1 -8 -8Z"
        words = t(24, th + 41, 22, "Click for the detailed view", "#ffffff")
        ax, ay = 418, th + 33
    else:
        panel = f"M640 0H{W - 8}a8 8 0 0 1 8 8V{h - 8}a8 8 0 0 1 -8 8H640Z"
        words = t(660, h / 2 - 5, 20, "Click for detailed view", "#ffffff") + t(660, h / 2 + 21, 17, "on my portfolio site", "#ffffff", w=400)
        ax, ay = 912, h / 2
    arrow = f"<path d='M{ax - 10} {ay + 10:g}L{ax + 10} {ay - 10:g}M{ax - 6} {ay - 10:g}H{ax + 10}V{ay + 6:g}' fill='none' stroke='#ffffff' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{h:g}' viewBox='0 0 {W} {h:g}' role='img'>"
            f"<title>{num} · {escape(text)}. Click for the detailed view on my portfolio site</title>"
            f"<rect width='{W}' height='{h:g}' rx='8' fill='{bar}'/><path d='{panel}' fill='{BLUE}'/>{body}{words}{arrow}</svg>\n")


out = Path(__file__).resolve().parent.parent / "assets" / "titles"
out.mkdir(parents=True, exist_ok=True)
for num, text in TITLES:
    for theme, colors in THEMES.items():
        if num in LINKED:
            (out / f"{num}-link-{theme}.svg").write_text(linked(num, text, *colors, False))
            (out / f"{num}-link-tall-{theme}.svg").write_text(linked(num, text, *colors, True))
        else:
            (out / f"{num}-{theme}.svg").write_text(svg(num, text, *colors))
