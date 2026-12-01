"""Build the BS202 course site: one browser-run page per lecture, plus an index.

Usage:  python build.py        (writes ./site)
Preview: python -m http.server --directory site
"""
import base64
import hashlib
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).parent
SITE = HERE / "site"
PACKAGE = HERE / "lecturekit"
WHEEL = "lecturekit-0.1.0-py3-none-any.whl"

PARTS = [  # (name, first lecture, last lecture)
    ("I. Probability spaces and counting methods", 1, 3),
    ("II. Discrete random variables", 4, 8),
    ("III. Continuous random variables", 9, 13),
    ("IV. Several random variables", 14, 17),
    ("V. Estimation", 18, 21),
    ("VI. Hypothesis testing and regression", 22, 27),
]

TITLES = {  # lecture number -> title shown on the index
    1: "Probability basics",
    2: "Properties of probability; counting methods",
    3: "Conditioning, independence, and Bayes' rule",
    4: "Random variables",
    5: "Discrete random variables: pmf, cdf, expectation",
    6: "Binomial and negative binomial models",
    7: "Hypergeometric and negative hypergeometric models",
    8: "Poisson models",
    9: "Continuous random variables; gamma and exponential distributions",
    10: "Guided Practice 1",
    11: "Expectations for continuous random variables; moment generating functions",
    12: "Uniform, beta and normal distributions",
    13: "The standard normal distribution; functions of random variables; quantiles",
    14: "Joint and conditional distributions",
    15: "Covariance and correlation",
    16: "Random samples and the law of large numbers",
    17: "The central limit theorem",
    18: "Estimators: bias, standard error and consistency",
    19: "Guided Practice 2",
    20: "Confidence intervals",
    21: "Methods of estimation",
    22: "Hypothesis testing",
    23: "p-values and t-tests",
    24: "Two-sample hypothesis testing",
    25: "Linear regression",
    26: "Least squares and model evaluation",
}

UNLISTED = set()  # published, but left off the index and the neighbours' arrows
DRAFTS = set()  # lectures kept in the repo but not published
EXTRAS = {"guided_practice_3_test": "guided_practice_3_test.py"}  # site folder -> notebook; published, but not on the index and without navigation arrows

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BS202a Introduction to Probability and Mathematical Statistics</title>
<link rel="stylesheet" href="katex/katex.min.css">
<style>
  body {{ font-family: "KaTeX_Main", "Latin Modern Roman", "CMU Serif", Georgia, serif; color: #111; background: #fff;
         max-width: 46rem; margin: 0 auto; padding: 2rem 1rem; font-size: 1.1rem; line-height: 1.5; }}
  .katex {{ font-size: 1em; }}
  .title {{ color: #1b458f; font-weight: 700; font-size: 1.9rem; text-align: center; margin: 1rem 0 .3rem; }}
  .inst {{ color: #1b458f; text-align: center; font-size: 1.2rem; }}
  .meta {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; row-gap: .4rem; margin: 1.8rem 0 1.6rem;
          padding: .9rem 1rem; font-size: .98rem; border-top: 1px solid #1b458f; border-bottom: 1.5px solid #1b458f; }}
  .meta-item {{ display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; }}
  .meta-item b {{ text-align: left; white-space: nowrap; }}
  .meta-item span {{ text-align: right; white-space: nowrap; }}
  .desc {{ margin: 0 0 1.6rem; color: #222; }}
  .syllabus-extra {{ margin-top: 2.2rem; padding-top: 1.2rem; border-top: 1px solid #d8d8d8; font-size: 1rem; }}
  .syllabus-extra h2 {{ font-size: 1.1rem; color: #1b458f; margin: 1rem 0 .3rem; }}
  .syllabus-extra h2:first-child {{ margin-top: 0; }}
  .syllabus-extra p, .syllabus-extra ul {{ margin: 0 0 .5rem; }}
  @media (max-width: 680px) {{ .meta {{ grid-template-columns: 1fr; }} }}
  h2 {{ font-size: 1.2rem; margin: 1.8rem 0 .4rem; }}
  ul {{ list-style: none; padding: 0; margin: 0; }}
  li {{ padding: .15rem 0; }}
  a {{ color: #1b458f; }}
  .none {{ opacity: .55; font-style: italic; }}
  .license {{ margin-top: 2.5rem; font-size: .9rem; opacity: .7; }}
</style></head><body>
<div class="title">Introduction to Probability<br>and Mathematical Statistics</div>
<div class="inst">Daegu Gyeongbuk Institute of Science and Technology<br>School of Undergraduate Studies</div>
<div class="meta">
  <div class="meta-item"><b>Course</b><span>BS202a</span></div>
  <div class="meta-item"><b>Semester</b><span>Fall 2026</span></div>
  <div class="meta-item"><b>Time</b><span>Mon, Wed 13:00-15:00</span></div>
  <div class="meta-item"><b>Room</b><span>E7 L22</span></div>
  <div class="meta-item"><b>Instructor</b><span>Professor Scarinci</span></div>
  <div class="meta-item"><b>Contact</b><span><a href="mailto:cscarinci@dgist.ac.kr">cscarinci@dgist.ac.kr</a></span></div>
  <div class="meta-item"><b>Office hours</b><span><a href="https://cal.com/cscarinci">Thu 10:45-11:45</a></span></div>
  <div class="meta-item"><b>Office</b><span>E7 L10</span></div>
  <div class="meta-item"><b>Document</b><span>Lecture notes</span></div>
  <div class="meta-item"><b>Lectures</b><span>{count} available</span></div>
</div>
<p class="desc">This course introduces the basic concepts of probability and mathematical statistics and their applications. Topics include probability models, random variables and their distributions, sampling distributions, estimation, hypothesis testing and simple linear regression. The main focus is on the definition of mathematical concepts, the study of their properties and relations, and their application to examples and data.</p>
{parts}
<div class="syllabus-extra">
  <h2>Prerequisites</h2>
  <p>Single-variable differential and integral calculus, including improper integrals, is required; multivariable calculus is recommended.</p>
  <h2>References</h2>
  <ul>
    <li><b>Main text:</b> <i>Mathematical Statistics with Applications</i>, Wackerly, Mendenhall and Scheaffer (Brooks/Cole)</li>
    <li><b>Supplementary:</b> <i>Probability and Statistical Inference</i>, Hogg, Tanis and Zimmerman (Pearson)</li>
  </ul>
</div>
<p class="license">&copy; 2026 Carlos Scarinci &middot; <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> &middot; <a href="https://github.com/cscarinci/bs202-fall26">GitHub</a></p>
<script src="katex/katex.min.js"></script>
<script>document.querySelectorAll(".math").forEach(el => katex.render(el.textContent, el, {{throwOnError: false}}));</script>
</body></html>
"""


NAV_CSS = """<style>
  .bs-nav { position: fixed; left: 1.1rem; bottom: 1.1rem; z-index: 50; display: flex; gap: .35rem;
             font-family: "KaTeX_Main", "Latin Modern Roman", "CMU Serif", Georgia, serif; font-size: .9rem; }
  .bs-nav a { color: #1b458f; text-decoration: none; opacity: .75; padding: .25rem .55rem; border-radius: .3rem;
               background: rgba(255,255,255,.85); border: 1px solid rgba(27,69,143,.25); transition: opacity .15s; }
  .bs-nav a:hover, .bs-nav a:focus-visible { opacity: 1; }
  .bs-nav a:focus-visible { outline: 2px solid #1b458f; outline-offset: 2px; }
  #root { padding-bottom: 3.5rem; }
  .bs-ask { position: fixed; right: 16px; bottom: 16px; z-index: 50; color: #1b458f; text-decoration: none; opacity: .75;
             padding: 3.5px 8px; border-radius: 4.5px; background: rgba(255,255,255,.85); border: 1px solid rgba(27,69,143,.25);
             display: inline-flex; align-items: center; transition: opacity .15s; }
  .bs-ask svg { width: 18px; height: 19.5px; }  /* px, not rem: the same size on the index and in the lectures */
  .bs-ask:hover, .bs-ask:focus-visible { opacity: 1; }
  .bs-ask:focus-visible { outline: 2px solid #1b458f; outline-offset: 2px; }
  @media print { .bs-nav, .bs-ask { display: none; } }
  @media (max-width: 1000px) {  /* narrow screens: a bottom bar instead of floating buttons */
    .bs-nav { left: 0; right: 0; bottom: 0; justify-content: center; padding: .35rem; background: #fff;
               border-top: 1px solid rgba(27,69,143,.25); }
    .bs-nav a { border: none; background: none; }
    .bs-nav:has(~ .bs-ask) { justify-content: flex-start; }
    .bs-nav ~ .bs-ask { right: 9px; bottom: 5px; z-index: 51; border: none; background: none; }
    #root { padding-bottom: 4rem; }
  }
</style>"""


def nav_html(number, numbers):
    """Subtle previous / index / next links for the page of lecture `number`."""
    ordered = sorted(numbers)
    i = ordered.index(number)
    links = []
    if i > 0:
        prev = ordered[i - 1]
        links.append(f'<a href="../Lecture_{prev:02d}/" title="Lecture {prev:02d}">&larr; {prev:02d}</a>')
    links.append('<a href="../" title="All lectures">Index</a>')
    if i + 1 < len(ordered):
        nxt = ordered[i + 1]
        links.append(f'<a href="../Lecture_{nxt:02d}/" title="Lecture {nxt:02d}">{nxt:02d} &rarr;</a>')
    return NAV_CSS + '<nav class="bs-nav">' + "".join(links) + "</nav>" + ask_html()


BUBBLE = (  # outline speech bubble, drawn in the link colour
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M4 5.5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1h-9l-4.5 3.5v-3.5H4a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1z"/></svg>'
)


def ask_html():
    """Bottom-right icon button linking to the questions and comments form."""
    if not QUESTIONS:
        return ""
    return f'<a class="bs-ask" href="{QUESTIONS}" target="_blank" rel="noopener" title="{ASK_TEXT}" aria-label="{ASK_TEXT}">{BUBBLE}</a>'


# python build.py --snapshot: run each notebook during the build and embed its outputs, so the page shows
# the header and figures at once while the browser is still loading Python (needs numpy and matplotlib)
SNAPSHOT = ["--execute", "--no-sandbox"] if "--snapshot" in sys.argv else []

# page-view counting with GoatCounter (goatcounter.com): the site code chosen at sign-up; "" turns it off
GOATCOUNTER = "cscarinci"

# share link of the course's Microsoft Forms form for questions and comments; "" hides the links to it
QUESTIONS = (
    "https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=LRqY0sLhfEau6kPCST8vRN-nk1Q9k4xFlhx6m6mvuZJUQk5JUE8wN1hHSzJRVEtZWkhPWVlFTFZLTi4u&r703d5ae20f8c4e00ab89e285392ca2b6="
    "%22BS202%20-%20Introduction%20to%20Probability%20and%20Mathematical%20Statistics%22"
)
ASK_TEXT = "Questions, comments, or suggestions?"
COUNTER = (
    f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
    if GOATCOUNTER
    else ""
)


def wheel(out):
    """The lecturekit wheel that each lecturekit page installs in the browser, with course.toml baked in."""
    out.mkdir(parents=True, exist_ok=True)
    path = out / WHEEL
    dist = "lecturekit-0.1.0.dist-info"
    files = {f"lecturekit/{p.relative_to(PACKAGE).as_posix()}": p.read_bytes()
             for p in PACKAGE.rglob("*") if p.is_file() and "__pycache__" not in p.parts and "katex" not in p.parts and p.name != "_course.toml"}  # katex: site files, not Python
    files["lecturekit/_course.toml"] = (HERE / "course.toml").read_bytes()
    files[f"{dist}/METADATA"] = b"Metadata-Version: 2.1\nName: lecturekit\nVersion: 0.1.0\n"
    files[f"{dist}/WHEEL"] = b"Wheel-Version: 1.0\nGenerator: lecturekit-build\nRoot-Is-Purelib: true\nTag: py3-none-any\n"
    record = []
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
            record.append(f"{name},sha256={digest},{len(data)}")
        record.append(f"{dist}/RECORD,,")
        z.writestr(f"{dist}/RECORD", "\n".join(record) + "\n")
    return path


def uses_lecturekit(path):
    return "import lecturekit" in path.read_text(encoding="utf-8")


def main():
    notebooks = {}
    for path in sorted(HERE.glob("W*_Lecture_*.py")):
        number = int(re.search(r"Lecture_(\d+)", path.stem).group(1))
        if number not in DRAFTS:
            notebooks[number] = path

    whl = wheel(HERE / "_wheel")
    env = os.environ | {"PYTHONPATH": os.pathsep.join(filter(None, [str(HERE), os.environ.get("PYTHONPATH")]))}
    for number, path in notebooks.items():
        print(f"exporting {path.name}")
        subprocess.run(
            ["marimo", "export", "html-wasm", str(path), "-o", str(SITE / f"Lecture_{number:02d}"), "--mode", "run", "-f", *SNAPSHOT],
            check=True,
            cwd=HERE,
            env=env,
        )
        if uses_lecturekit(path):
            (SITE / f"Lecture_{number:02d}" / "public").mkdir(exist_ok=True)
            shutil.copy(whl, SITE / f"Lecture_{number:02d}" / "public" / WHEEL)
    for folder, name in EXTRAS.items():
        print(f"exporting {name}")
        subprocess.run(
            ["marimo", "export", "html-wasm", name, "-o", str(SITE / folder), "--mode", "run", "-f", *SNAPSHOT],
            check=True,
            cwd=HERE,
            env=env,
        )
    shutil.rmtree(HERE / "_wheel")
    shutil.copytree(PACKAGE / "katex", SITE / "katex", dirs_exist_ok=True)  # labels of the 3D figures, offline
    style = f"<style>{(PACKAGE / 'style.css').read_text(encoding='utf-8')}</style>"
    widget_style = (
        '<style title="marimo-lk-widgets">'
        r':host(marimo-slider) .min-w-\[16px\] { min-width: 5.5ch !important; font-variant-numeric: tabular-nums; text-align: left; white-space: nowrap; }'
        '</style>'
    )
    site_class = '<script>document.documentElement.classList.add("lk-site")</script>'  # style.css: dims the controls until Python runs

    for number in notebooks:  # previous / next navigation, injected into each exported page
        page = SITE / f"Lecture_{number:02d}" / "index.html"
        html = re.sub(r'<nav class="bs-nav">.*?</nav>(<a class="bs-ask".*?</a>)?', "", page.read_text(encoding="utf-8"), flags=re.S)
        html = html.replace("</body>", nav_html(number, set(notebooks) - (UNLISTED - {number})) + "</body>", 1)
        html = re.sub(r"<script data-goatcounter=.*?</script>", "", html, flags=re.S).replace("</head>", COUNTER + "</head>", 1)
        if uses_lecturekit(notebooks[number]):
            html = html.replace("</head>", style + widget_style + site_class + "</head>", 1)
        page.write_text(html, encoding="utf-8")

    covered = {n for _, first, last in PARTS for n in range(first, last + 1)}
    for number in sorted(set(notebooks) - covered):
        print(f"warning: lecture {number:02d} is outside every part in PARTS and will not appear on the index")

    def render_title(s):
        return re.sub(r"\$([^$]+)\$", r'<span class="math">\1</span>', s)

    sections = []
    for name, first, last in PARTS:
        items = [
            f'<li><a href="Lecture_{n:02d}/">Lecture {n:02d}</a> - {render_title(TITLES.get(n, ""))}</li>'
            for n in range(first, last + 1)
            if n in notebooks and n not in UNLISTED
        ]
        body = "<ul>" + "".join(items) + "</ul>" if items else '<div class="none">not yet available</div>'
        sections.append(f"<h2>{name}</h2>{body}")

    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.format(count=len(set(notebooks) - UNLISTED), parts="\n".join(sections)).replace("</body>", NAV_CSS + ask_html() + "</body>", 1).replace("</head>", COUNTER + "</head>", 1), encoding="utf-8")
    (SITE / ".nojekyll").write_text("")
    print(f"wrote {SITE / 'index.html'}")


if __name__ == "__main__":
    main()
