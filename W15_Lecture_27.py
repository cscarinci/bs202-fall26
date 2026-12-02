# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo==0.25.1",
#     "numpy",
#     "matplotlib",
#     "pandas",
#     "scipy",
#     "requests; sys_platform != 'emscripten'",
# ]
# ///

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 27 · Guided Practice 3", css_file="guided_practice_3.css")


@app.cell(hide_code=True)
def _():
    import marimo as mo
    import matplotlib
    import numpy as np
    from matplotlib.figure import Figure

    matplotlib.rcParams.update({"font.size": 14, "font.family": "serif", "font.serif": ["cmr10", "DejaVu Serif"], "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.unicode_minus": False})
    return Figure, mo, np


@app.cell(hide_code=True)
def _(mo, np):
    BLUE, RED, PINK, LIGHT, GREY = "#3f5f8f", "#a8554c", "#e6c7c3", "#e3ebf4", "#9a9a9a"
    WIDTH = 7.4
    THETA = 20.0  # fixed ground truth for the simulated shuttle, in minutes

    def header(document, running=""):
        return mo.Html(f"""
    <div class="bs-head">
      <div class="bs-running">BS202 &bull; {running}</div>
      <div class="bs-title">Introduction to Probability<br>and Mathematical Statistics</div>
      <div class="bs-inst">Daegu Gyeongbuk Institute of Science and Technology<br>School of Undergraduate Studies</div>
      <div class="bs-meta">
        <b>Document</b><span>{document}</span><b>Course</b><span>BS202a</span>
        <b>Date</b><span>December 2, 2026</span><b>Instructor</b><span>Professor Scarinci</span>
      </div>
    </div>
    """)

    def plain_axes(ax):
        ax.tick_params(labelsize=11)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)

    def repeat_button():
        return mo.ui.button(label="Repeat", value=0, on_click=lambda v: v + 1)

    def estimates(x):
        n = x.shape[-1]
        ml = np.max(x, axis=-1)
        mm = 2 * np.mean(x, axis=-1)
        return ml, mm, (n + 1) / n * ml

    def exact_mse(n, theta):
        n = np.asarray(n, dtype=float)
        return 2 * theta**2 / ((n + 1) * (n + 2)), theta**2 / (3 * n), theta**2 / (n * (n + 2))

    def readout(markdown):
        return mo.md(markdown)

    return BLUE, GREY, LIGHT, PINK, RED, THETA, WIDTH, estimates, exact_mse, header, plain_axes, readout, repeat_button


@app.cell(hide_code=True)
def _(header):
    header("Guided Practice 3", "Guided Practice 3")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Question 1

    **The hidden parameter.** A campus shuttle departs every $\theta$ minutes, where $\theta$ is unknown. Passengers arrive independently at uniformly random times within a departure interval. Their waiting times form a random sample

    $$X_1,\ldots,X_n \sim \operatorname{Unif}(0,\theta).$$

    (a) **Work in pairs.** Use the waiting times in Simulation 1.

    - **Student A:** calculate $\hat\theta_n^{\mathrm{MLE}}=\max_{1\le i\le n}X_i$.
    - **Student B:** calculate $\hat\theta_n^{\mathrm{MoM}}=2M_n$, where $M_n=\frac1n\sum_i X_i$.

    Check with "Show estimators". Can either estimate be smaller than the largest observation or exceed $\theta$?
    """)
    return


@app.cell(hide_code=True)
def _(mo, repeat_button):
    q1_sample_n = mo.ui.slider(steps=[3, 5, 10, 20], value=5, label="$n$", show_value=True)
    q1_sample_repeat = repeat_button()
    q1_sample_est = mo.ui.checkbox(label="Show estimators", value=False)
    q1_sample_truth = mo.ui.checkbox(label="Reveal the true parameter", value=False)
    return q1_sample_est, q1_sample_n, q1_sample_repeat, q1_sample_truth


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, THETA, WIDTH, estimates, mo, np, plain_axes, q1_sample_est, q1_sample_n, q1_sample_repeat, q1_sample_truth):
    _n = q1_sample_n.value
    # One fixed stream per repetition; increasing n appends observations.
    _x = np.random.default_rng(11 + q1_sample_repeat.value).uniform(0, THETA, 20)[:_n]
    _ml, _mm, _ = estimates(_x)
    q1_sample_fig = Figure(figsize=(WIDTH, 2.3))
    _ax = q1_sample_fig.subplots()
    _ax.scatter(_x, np.zeros(_n), s=34 if _n <= 20 else 17, color=BLUE, alpha=.72, zorder=3)
    if q1_sample_est.value:
        _ax.axvline(_ml, color=BLUE, lw=1.8, label=r"$\hat\theta_n^{\mathrm{MLE}}$")
        _ax.axvline(_mm, color=RED, lw=1.8, ls="--", label=r"$\hat\theta_n^{\mathrm{MoM}}$")
    if q1_sample_truth.value:
        _ax.axvline(THETA, color="black", lw=1.2, ls=":", label=r"$\theta$")
    if q1_sample_est.value or q1_sample_truth.value:
        _ax.legend(loc="upper center", ncol=3, fontsize=11, frameon=False)
    _hi = max(float(_x.max()), float(_mm), THETA if q1_sample_truth.value else 0)
    _ax.set(xlim=(0, 1.1 * _hi), ylim=(-.35, .65), yticks=[], xlabel="waiting time (min)")
    _ax.spines["left"].set_visible(False)
    plain_axes(_ax)
    q1_sample_fig.tight_layout()
    _values = ", ".join(f"{x:.3f}" for x in _x[:20])
    if _n > 20:
        _values += f", … (first 20 of {_n})"
    _lines = [f"**Waiting times (min):** {_values}"]
    if q1_sample_est.value:
        _lines.append(f"MLE: **{_ml:.3f} min** &nbsp;&nbsp; MoM: **{_mm:.3f} min**")
        if _mm < _ml:
            _lines.append("The MoM estimate is smaller than the largest observed waiting time.")
    if q1_sample_truth.value:
        _lines.append(f"True parameter θ: **{THETA:g} min**")
    q1_sample_text = mo.md("\n\n".join(_lines))
    return q1_sample_fig, q1_sample_text


@app.cell(hide_code=True)
def _(mo, q1_sample_est, q1_sample_fig, q1_sample_n, q1_sample_repeat, q1_sample_text, q1_sample_truth):
    mo.accordion({"Simulation 1": mo.vstack([
        mo.md("Compute the estimates before revealing them."),
        mo.hstack([q1_sample_n, q1_sample_repeat], justify="start", gap=2, wrap=True),
        mo.hstack([q1_sample_est, q1_sample_truth], justify="start", gap=2, wrap=True),
        q1_sample_fig, q1_sample_text,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) Predict which estimator has smaller MSE. Check in Simulation 2 for different $n$.

    $$\operatorname{MSE}(\hat\theta)=E[(\hat\theta-\theta)^2]=\operatorname{Var}(\hat\theta)+\operatorname{Bias}(\hat\theta)^2.$$

    Which estimator is unbiased? Which has smaller MSE?
    """)
    return


@app.cell(hide_code=True)
def _(mo, repeat_button):
    q1_mc_n = mo.ui.slider(steps=[1, 2, 3, 5, 10, 20, 50, 100], value=5, label="$n$", show_value=True)
    q1_mc_theta = mo.ui.slider(5, 40, 5, value=20, label=r"$\theta$ (min)", show_value=True)
    q1_mc_repeat = repeat_button()
    return q1_mc_n, q1_mc_repeat, q1_mc_theta


@app.cell(hide_code=True)
def _(BLUE, Figure, LIGHT, PINK, RED, WIDTH, estimates, np, plain_axes, q1_mc_n, q1_mc_repeat, q1_mc_theta, readout):
    _n, _theta = q1_mc_n.value, q1_mc_theta.value
    _r = 10000
    _samples = np.random.default_rng(2026 + q1_mc_repeat.value).uniform(0, _theta, (_r, _n))
    _ml, _mm, _ = estimates(_samples)
    q1_mc_fig = Figure(figsize=(WIDTH, 4.8))
    _axes = q1_mc_fig.subplots(2, 1, sharex=True)
    _lo = min(_ml.min(), _mm.min(), _theta)
    _hi = max(_ml.max(), _mm.max(), _theta)
    _pad = .04 * (_hi - _lo)
    for _ax, _v, _color, _fill, _label in zip(_axes, (_ml, _mm), (BLUE, RED), (LIGHT, PINK), ("Maximum likelihood", "Method of moments")):
        _ax.hist(_v, bins=40, density=True, color=_fill, edgecolor="white", lw=.35)
        _ax.axvline(_theta, color="black", lw=1.2, ls=":", label=r"true $\theta$")
        _ax.axvline(_v.mean(), color=_color, lw=1.8, label="mean of estimates")
        _ax.set_title(_label, fontsize=13, loc="left", color=_color)
        _ax.set_xlim(max(0, _lo - _pad), _hi + _pad)
        _ax.set_ylabel("density", fontsize=11)
        _ax.legend(loc="upper right", fontsize=10, frameon=False)
        plain_axes(_ax)
    _axes[-1].set_xlabel("estimated interval (min)")
    q1_mc_fig.tight_layout()
    q1_mc_table = readout("""|  | MLE | MoM |
|:--|--:|--:|
| Mean estimate (min) | %.3f | %.3f |
| Bias (min) | %+.3f | %+.3f |
| Variance (min²) | %.3f | %.3f |
| MSE (min²) | %.3f | %.3f |""" % (_ml.mean(), _mm.mean(), _ml.mean()-_theta, _mm.mean()-_theta, _ml.var(), _mm.var(), np.mean((_ml-_theta)**2), np.mean((_mm-_theta)**2)))
    return q1_mc_fig, q1_mc_table


@app.cell(hide_code=True)
def _(mo, q1_mc_fig, q1_mc_n, q1_mc_repeat, q1_mc_table, q1_mc_theta):
    mo.accordion({"Simulation 2": mo.vstack([
        mo.md(r"Estimates from $10\,000$ independent samples of size $n$."),
        mo.hstack([q1_mc_n, q1_mc_theta, q1_mc_repeat], justify="start", gap=2, wrap=True),
        q1_mc_fig, q1_mc_table,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) Explain your observations mathematically. Let $Y=\max(X_1,\ldots,X_n)$.

    - **Student A:** derive $F_Y(y)$ and use it to compute $E[Y]$ and $E[Y^2]$.
    - **Student B:** compute $E[2M_n]$ and $\operatorname{Var}(2M_n)$, where $M_n=\frac1n\sum_{i=1}^n X_i$.

    **Together**, find the bias and MSE of both estimators. For which $n$ is the biased estimator more accurate in the MSE sense?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"Hint": mo.md(r"""Use $P(Y\le y)=P(X_1\le y,\ldots,X_n\le y)$ and independence. Differentiate the CDF, then integrate $y f_Y(y)$ and $y^2f_Y(y)$ over the support. Recall $E[X_i]=\theta/2$ and $\operatorname{Var}(X_i)=\theta^2/12$.""")})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) Can you construct an even better estimator? Find a constant $c_n$ such that $\tilde\theta=c_nY$ is unbiased. Calculate its MSE and compare all three estimators.

    How does MSE change when $n$ doubles?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    q1_cmp_n = mo.ui.slider(1, 100, 1, value=10, label="$n$", show_value=True)
    return (q1_cmp_n,)


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, WIDTH, exact_mse, np, plain_axes, q1_cmp_n):
    _n = q1_cmp_n.value
    _ns = np.arange(1, 101)
    _curves = exact_mse(_ns, 1.0)
    _current = exact_mse(_n, 1.0)
    q1_cmp_fig = Figure(figsize=(WIDTH, 3.7))
    _ax = q1_cmp_fig.subplots()
    for _curve, _m, _color, _ls, _label in zip(_curves, _current, (BLUE, RED, GREY), ("-", "--", "-."), ("MLE", "MoM", "Bias-corrected MLE")):
        _ax.loglog(_ns, _curve, color=_color, ls=_ls, lw=1.8, label=_label)
        _ax.scatter([_n], [_m], color=_color, s=35, zorder=4)
    _ax.axvline(_n, color=GREY, lw=.8, ls=":")
    _ax.set(xlim=(1, 100), xlabel="sample size $n$ (log scale)", ylabel=r"$\operatorname{MSE}/\theta^2$ (log scale)")
    _ax.legend(frameon=False, fontsize=11)
    plain_axes(_ax)
    q1_cmp_fig.tight_layout()
    return (q1_cmp_fig,)


@app.cell(hide_code=True)
def _(exact_mse, mo, q1_cmp_n, readout):
    _ml, _mm, _bc = exact_mse(q1_cmp_n.value, 1.0)
    q1_cmp_table = readout("""|  | Normalized MSE |
|:--|--:|
| MLE | %.6f |
| MoM | %.6f |
| Bias-corrected MLE | %.6f |
| MoM / MLE | %.3f |""" % (_ml, _mm, _bc, _mm / _ml))
    return (q1_cmp_table,)


@app.cell(hide_code=True)
def _(mo, q1_cmp_fig, q1_cmp_n, q1_cmp_table):
    mo.accordion({"Simulation 3": mo.vstack([
        mo.md(r"The curves show the exact MSE divided by $\theta^2$. Compare the rates at which the three curves decrease."),
        q1_cmp_n, q1_cmp_fig, q1_cmp_table,
    ])})
    return


@app.cell(hide_code=True)
def _():
    # TA configuration only. No editable URL field in the student interface.
    GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1CJ_Jmry4BZ9QPxwfODr6fLVxx82_oEdHArD98nmkMjQ/edit?gid=1195858776#gid=1195858776"  # reuse the configured tab; clear test rows before class
    USE_SYNTHETIC_DATA = False  # True only for an explicit offline smoke test
    return GOOGLE_SHEET_URL, USE_SYNTHETIC_DATA


@app.cell(hide_code=True)
def _():
    import io
    import re
    from urllib.parse import urlparse, parse_qs, urlencode
    import pandas as pd
    from scipy import stats
    return io, parse_qs, pd, re, stats, urlencode, urlparse


@app.cell(hide_code=True)
def _(io, np, parse_qs, pd, re, urlencode, urlparse):
    def q2_sheet_urls(url):
        parsed = urlparse(url.strip())
        if parsed.scheme != 'https' or parsed.netloc != 'docs.google.com':
            raise ValueError('Use an https://docs.google.com/spreadsheets/ link.')
        match = re.fullmatch(r'/spreadsheets/d/([A-Za-z0-9_-]+)(?:/(?:edit|export|view|copy))?/?', parsed.path)
        if not match:
            raise ValueError('Use the normal Google Sheets edit/share URL, not a published HTML link.')
        sheet_id = match.group(1)
        gid = parse_qs(parsed.fragment).get('gid', parse_qs(parsed.query).get('gid', ['0']))[0]
        if not gid.isdigit():
            raise ValueError('The sheet tab gid must be numeric.')
        base = f'https://docs.google.com/spreadsheets/d/{sheet_id}'
        return f'{base}/edit#gid={gid}', f'{base}/export?{urlencode({"format":"csv", "gid":gid})}'

    async def q2_fetch_csv(url):
        import sys
        if sys.platform == "emscripten":
            # Pyodide: browser fetch, subject to the remote server's CORS policy.
            from pyodide.http import pyfetch
            response = await pyfetch(url, method="GET", credentials="omit", cache="no-store")
            if not response.ok:
                raise ValueError(f"CSV download failed (HTTP {response.status}).")
            raw = await response.bytes()
        else:
            import requests
            response = requests.get(url, timeout=(5, 15), headers={"Cache-Control": "no-cache"})
            response.raise_for_status()
            raw = response.content
            if "text/html" in response.headers.get("Content-Type", "").lower():
                raise ValueError("Google returned HTML rather than CSV. Check sharing permissions.")
        if raw.lstrip().lower().startswith((b"<!doctype html", b"<html")):
            raise ValueError("Google returned HTML rather than CSV. Check sharing permissions and sheet link.")
        return raw

    def q2_clean_csv(raw):
        frame = pd.read_csv(io.BytesIO(raw), dtype=str, encoding='utf-8-sig', skip_blank_lines=True)
        frame.columns = [str(c).strip().lower().replace(' ', '_') for c in frame.columns]
        if 'name' not in frame.columns:
            if 'student_name' in frame.columns:
                frame = frame.rename(columns={'student_name': 'name'})
            elif 'student' in frame.columns and 'pair_id' not in frame.columns:
                frame = frame.rename(columns={'student': 'name'})
        required = ['name', 'dominant', 'non_dominant']
        if not set(required).issubset(frame.columns):
            raise ValueError('Expected CSV headers: name, dominant, non_dominant')
        frame = frame[required].copy()
        for column in required:
            frame[column] = frame[column].str.strip().replace('', np.nan)
        frame = frame.dropna(how='all')
        for column in ['dominant', 'non_dominant']:
            frame[column] = pd.to_numeric(frame[column], errors='coerce')
        good = (frame['name'].notna() & np.isfinite(frame['dominant']) & np.isfinite(frame['non_dominant'])
                & frame['dominant'].between(100, 1500) & frame['non_dominant'].between(100, 1500))
        clean = frame.loc[good].sort_values(['name', 'dominant', 'non_dominant']).reset_index(drop=True)
        clean['difference'] = clean['non_dominant'] - clean['dominant']
        return clean, int((~good).sum())
    return q2_clean_csv, q2_fetch_csv, q2_sheet_urls


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Question 2

    **Can we trust our experiment?** Is there a difference in mean reaction time between the dominant and non-dominant hand?

    (a) **Work in pairs.** Complete the Reaction time experiment on one device, then enter each student's two recorded times (ms) in their own named row in Google Sheets.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    q2_reaction_html = r"""<!doctype html><html lang="en"><meta charset="utf-8"><style>
    *{box-sizing:border-box}body{font-family:Georgia,serif;color:#263b59;margin:8px;background:#fff}h3{font-size:17px;margin:4px 0 10px}button{font:inherit;cursor:pointer}#arena{display:block;width:100%;height:115px;border:1px solid #3f5f8f;border-radius:4px;background:#e3ebf4;color:#263b59;font-size:20px;touch-action:manipulation}#arena:focus-visible{outline:3px solid #111;outline-offset:2px}#reset{background:white;border:1px solid #9a9a9a;color:#263b59;padding:5px 10px;border-radius:4px}p{font-size:14px;line-height:1.3;margin:8px 0}#result{font-weight:bold;font-size:17px;min-height:25px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #d7dce3;padding:5px;text-align:center}select{font:inherit;font-size:14px;margin:0 5px 7px}label{font-size:14px}</style>
    <h3>Reaction time experiment</h3>
    <label for="trial">Trial:</label><select id="trial"><option value="practice">Practice (not recorded)</option><option value="ad">A — dominant</option><option value="an">A — non-dominant</option><option value="bn">B — non-dominant</option><option value="bd">B — dominant</option></select>
    <button id="arena" type="button">Click to start</button><p id="result" role="status">Wait for green, then click.</p>
    <table><thead><tr><th>Student</th><th>Dominant (ms)</th><th>Non-dominant (ms)</th></tr></thead><tbody><tr><td>A</td><td id="ad">—</td><td id="an">—</td></tr><tr><td>B</td><td id="bd">—</td><td id="bn">—</td></tr></tbody></table><p>Copy these four numbers to Google Sheets. <button id="reset" type="button">Reset all</button></p>
    <script>
    const arena=document.getElementById('arena'), trial=document.getElementById('trial'), result=document.getElementById('result');
    let state='idle', timeout=null, raf=null, onset=0, active='practice', records={};
    const order=['ad','an','bn','bd'];
    function show(text,bg,fg){arena.textContent=text;arena.style.background=bg;arena.style.color=fg;}
    function idle(message){clearTimeout(timeout);cancelAnimationFrame(raf);state='idle';trial.disabled=false;show('Click to start','#e3ebf4','#263b59');result.textContent=message;}
    arena.addEventListener('click',()=>{
      if(state==='idle'){
        active=trial.value;
        if(active!=='practice' && Object.hasOwn(records,active)){result.textContent='Already recorded. Select another trial.';return;}
        state='waiting';trial.disabled=true;show('Wait…','#a8554c','#fff');result.textContent='Do not click yet.';
        timeout=setTimeout(()=>{raf=requestAnimationFrame(()=>{if(state!=='waiting')return;show('CLICK NOW','#38804b','#fff');onset=performance.now();state='ready';});},1400+Math.random()*2200);
      } else if(state==='waiting'){idle('Too early — retry this trial.');}
      else if(state==='ready'){
        const elapsed=Math.round(performance.now()-onset);
        if(elapsed<100 || elapsed>1500){idle('Invalid trial (<100 or >1500 ms) — retry.');return;}
        if(active!=='practice'){records[active]=elapsed;document.getElementById(active).textContent=elapsed;}
        idle(elapsed+' ms'+(active==='practice'?' (practice)':' — recorded'));
        if(active!=='practice'){const next=order.find(k=>!Object.hasOwn(records,k));if(next)trial.value=next;else result.textContent+=' · All four trials complete.';}
      }
    });
    document.addEventListener('visibilitychange',()=>{if(document.hidden && state!=='idle')idle('Interrupted — retry this trial.');});
    document.getElementById('reset').addEventListener('click',()=>{if(Object.keys(records).length && !confirm('Clear all four recorded trials?'))return;records={};for(const k of order)document.getElementById(k).textContent='—';trial.value='practice';idle('Ready for practice.');});
    </script></html>"""
    mo.accordion({"Reaction time experiment": mo.iframe(q2_reaction_html, height="370px")})
    return (q2_reaction_html,)


@app.cell(hide_code=True)
def _(GOOGLE_SHEET_URL, USE_SYNTHETIC_DATA, mo, q2_sheet_urls):
    q2_load = mo.ui.run_button(label="Load / reload class dataset")
    if USE_SYNTHETIC_DATA:
        _link = mo.md("**Synthetic test mode** — no classroom observations.").callout(kind="warn")
    else:
        try:
            _edit, _csv = q2_sheet_urls(GOOGLE_SHEET_URL)
            _link = mo.md(f"[Open class Google Sheets]({_edit})")
        except ValueError:
            _link = mo.md("The class spreadsheet has not been configured by the TA.").callout(kind="warn")
    mo.vstack([_link, q2_load])
    return (q2_load,)


@app.cell(hide_code=True)
async def _(GOOGLE_SHEET_URL, USE_SYNTHETIC_DATA, mo, np, q2_clean_csv, q2_fetch_csv, q2_load, q2_sheet_urls):
    import hashlib as _hashlib
    from datetime import datetime as _datetime, timezone as _timezone
    mo.stop(not q2_load.value, mo.md("Load the dataset after the TA confirms that collection is complete."))
    try:
        if USE_SYNTHETIC_DATA:
            # Embed the fallback so it is available even in the browser filesystem.
            _raw = b'name,dominant,non_dominant\nParticipant 01,240,265\nParticipant 02,280,285\nParticipant 03,256,249\nParticipant 04,231,248\nParticipant 05,270,282\nParticipant 06,295,313\nParticipant 07,245,268\nParticipant 08,272,263\nParticipant 09,310,324\nParticipant 10,233,248\nParticipant 11,292,296\nParticipant 12,255,273\nParticipant 13,265,281\nParticipant 14,215,247\nParticipant 15,286,279\nParticipant 16,304,338\nParticipant 17,246,256\nParticipant 18,226,238\nParticipant 19,263,284\nParticipant 20,290,306\nParticipant 21,252,237\nParticipant 22,277,285\nParticipant 23,241,260\nParticipant 24,285,274\nParticipant 25,,\nParticipant 26,,\n'
            q2_data_label = "Embedded synthetic CSV (NOT classroom observations)"
        else:
            _, _csv_url = q2_sheet_urls(GOOGLE_SHEET_URL)
            _raw = await q2_fetch_csv(_csv_url)
            q2_data_label = "Google Sheets (remote CSV)"
        class_df, q2_excluded = q2_clean_csv(_raw)
        q2_snapshot = _hashlib.sha256(class_df.to_csv(index=False).encode()).hexdigest()[:12]
        q2_loaded_at = _datetime.now(_timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    except Exception as _error:
        mo.stop(True, mo.md(f"**Load failed.** {str(_error)}\n\nCheck the configured URL, sheet sharing permissions, CSV headers and connectivity. In a hosted browser, cross-origin (CORS) restrictions can also prevent loading. Ask the TA for assistance.").callout(kind="danger"))
    _status = mo.md(f"**Loaded from:** {q2_data_label}  \n**Valid participants:** {len(class_df)} · **Excluded incomplete/invalid rows:** {q2_excluded}  \n**Snapshot:** `{q2_snapshot}` · {q2_loaded_at}")
    # Names are needed only for entry in Sheets, not for the displayed analysis.
    _display = class_df.drop(columns='name').copy()
    _display.insert(0, 'participant', np.arange(1, len(_display)+1))
    _summary = mo.md(f"Mean difference: **{class_df['difference'].mean():.3f} ms** · Sample SD: **{class_df['difference'].std(ddof=1):.3f} ms**") if len(class_df)>=2 else mo.md('At least two complete participant records are needed for the test.').callout(kind='warn')
    mo.vstack([_status, mo.ui.table(_display, selection=None), _summary])
    return class_df, q2_data_label, q2_snapshot


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) **Analyse the class data.** Let $X_i,Y_i$ be student $i$'s dominant and non-dominant times, and $D_i=Y_i-X_i$.

    - **Student A:** use the reported $M_n^D,S_n^D$ to calculate the standard error.
    - **Student B:** write $H_0,H_1$, the $t$-statistic and the rejection region at $\alpha=5\%$.

    **Together:** compute $t$, read $p$ from "Check your calculations", and decide. Assume independent, approximately normal differences.
    """)
    return


@app.cell(hide_code=True)
def _(np, stats):
    def q2_t_summary(d):
        d = np.asarray(d, dtype=float)
        n = len(d)
        if n < 2 or not np.isfinite(d).all():
            raise ValueError('At least two valid differences are required.')
        mean, sd = float(d.mean()), float(d.std(ddof=1))
        if sd <= 0:
            raise ValueError('The sample standard deviation is zero; the t-statistic is undefined.')
        se = sd / np.sqrt(n)
        t = mean / se
        critical = stats.t.ppf(.975, n-1)
        p = 2*stats.t.sf(abs(t), n-1)
        return dict(n=n, mean=mean, sd=sd, se=se, t=t, critical=critical, p=p, lo=mean-critical*se, hi=mean+critical*se)

    def q2_power(n, delta, sigma, alpha):
        n = np.asarray(n, dtype=float)
        critical = stats.t.ppf(1-alpha/2, n-1)
        noncentrality = np.abs(np.asarray(delta))*np.sqrt(n)/sigma
        left = stats.nct.cdf(-critical, n-1, noncentrality)
        right = stats.nct.sf(critical, n-1, noncentrality)
        # Opposite-tail probability is at most Phi(-lambda). Only replace
        # non-finite values by zero when that bound is below 1e-9.
        left = np.where(np.isnan(left) & (noncentrality >= 6), 0.0, left)
        # Rare numerical failures outside this regime: integrate conditional
        # normal tail probabilities over the chi-square denominator.
        if not np.all(np.isfinite(left + right)):
            from scipy.integrate import quad
            df, c, lam, l, r = np.broadcast_arrays(n-1, critical, noncentrality, left, right)
            l, r = l.copy(), r.copy()
            for idx in np.ndindex(df.shape):
                if not np.isfinite(l[idx]):
                    l[idx] = quad(lambda u: stats.norm.cdf(-c[idx]*np.sqrt(stats.chi2.ppf(u, df[idx])/df[idx])-lam[idx]), 0, 1, epsabs=1e-10)[0]
                if not np.isfinite(r[idx]):
                    r[idx] = quad(lambda u: stats.norm.sf(c[idx]*np.sqrt(stats.chi2.ppf(u, df[idx])/df[idx])-lam[idx]), 0, 1, epsabs=1e-10)[0]
            left, right = l, r
        return np.clip(left + right, 0, 1)
    return q2_power, q2_t_summary


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, WIDTH, class_df, mo, np, plain_axes, q2_t_summary, stats):
    try:
        q2_summary = q2_t_summary(class_df['difference'])
    except ValueError as _error:
        mo.stop(True, mo.md(str(_error)).callout(kind='warn'))
    _s = q2_summary
    q2_data_fig = Figure(figsize=(WIDTH, 3.6))
    _a, _b = q2_data_fig.subplots(1, 2)
    for _x,_y in class_df[['dominant','non_dominant']].to_numpy():
        _a.plot([0,1],[_x,_y], marker='o', ms=3.5, lw=1, alpha=.65, color=BLUE if _y>=_x else RED)
    _a.set(xticks=[0,1], xticklabels=['Dominant','Non-dominant'], ylabel='reaction time (ms)', xlim=(-.25,1.25))
    _a.set_title('Paired observations', fontsize=13)
    _b.hist(class_df['difference'], bins='auto', color=BLUE, alpha=.65, edgecolor='white')
    _b.axvline(0, color=GREY, ls=':', label='zero')
    _b.axvline(_s['mean'], color=RED, label='sample mean')
    _b.set(xlabel='difference (ms)', ylabel='count'); _b.legend(fontsize=10,frameon=False)
    _b.set_title('Distribution of differences', fontsize=13)
    for _ax in [_a,_b]: plain_axes(_ax)
    q2_data_fig.tight_layout()
    q2_test_fig = Figure(figsize=(WIDTH, 2.8)); _ax=q2_test_fig.subplots()
    _lim = max(4.5, min(12, abs(_s['t'])+1), _s['critical']+.5)
    _grid=np.linspace(-_lim,_lim,900); _density=stats.t.pdf(_grid,_s['n']-1)
    _ax.plot(_grid,_density,color=BLUE,lw=1.7)
    _ax.fill_between(_grid,_density,where=np.abs(_grid)>=_s['critical'],color=RED,alpha=.25,label='rejection region')
    _ax.axvline(np.clip(_s['t'],-_lim,_lim),color=RED,lw=1.6,ls='--',label=f"observed t = {_s['t']:.2f}")
    _ax.set(xlabel='test statistic',ylabel='density',title=f"Null distribution: t ({_s['n']-1} df)"); _ax.legend(frameon=False,fontsize=10); plain_axes(_ax); q2_test_fig.tight_layout()
    q2_test_text=mo.md(f"""| Statistic | Value |
|:--|--:|
| $n$ | {_s['n']} |
| Mean difference (ms) | {_s['mean']:.3f} |
| Sample SD (ms) | {_s['sd']:.3f} |
| Standard error (ms) | {_s['se']:.3f} |
| Observed $t$ | {_s['t']:.4f} |
| Critical value | ±{_s['critical']:.4f} |
| $p$-value | {_s['p']:.6g} |
| 95% CI for mean difference (ms) | [{_s['lo']:.3f}, {_s['hi']:.3f}] |

**Decision at 5%:** {'Reject' if _s['p']<=.05 else 'Do not reject'} $H_0$.""")
    return q2_data_fig, q2_summary, q2_test_fig, q2_test_text


@app.cell(hide_code=True)
def _(mo, q2_data_fig, q2_test_fig, q2_test_text):
    mo.accordion({'Class data visualisation': q2_data_fig, 'Check your calculations': mo.vstack([q2_test_text,q2_test_fig])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) **Which study is more convincing?** Two independent studies report paired differences:

    | | Study A | Study B |
    |:--|--:|--:|
    | $n$ | 9 | 900 |
    | $M_n^D$ (ms) | 30 | 6 |
    | $S_n^D$ (ms) | 60 | 60 |

    - **Student A:** compute $t_A$. 
    - **Student B:** compute $t_B$. 
    
    **Together:** Check the decisions at 5%. Does a larger effect imply stronger statistical evidence?
    """)
    return


@app.cell(hide_code=True)
def _(mo, stats):
    _ta, _tb = 1.5, 3.0
    _pa, _pb = 2*stats.t.sf(_ta,8), 2*stats.t.sf(_tb,899)
    mo.accordion({'Check the two studies': mo.md(f"Study A: **t = {_ta:.2f}, p = {_pa:.4f}** (do not reject).  \nStudy B: **t = {_tb:.2f}, p = {_pb:.4f}** (reject).")})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) **Can we miss a real effect?** Assume independent $D_i\sim\mathcal N(\mu_D,\sigma_D^2)$, using $S_n^D$ as the planning SD.

    Explore $K(\mu_D)=P(T\in R_\alpha;\mu_D)$. How do $n$, $\mu_D$ and $\alpha$ affect power? What happens to Type II error when $\alpha$ decreases?
    """)
    return


@app.cell(hide_code=True)
def _(mo,q2_summary):
    q2_pow_n=mo.ui.slider(2,200,1,value=min(200,q2_summary['n']),label='$n$',show_value=True)
    q2_pow_delta=mo.ui.slider(-60,60,1,value=20,label=r'true $\mu_D$ (ms)',show_value=True)
    q2_pow_alpha=mo.ui.radio(options={'1%':.01,'5%':.05,'10%':.10},value='5%',label=r'$\alpha$',inline=True)
    return q2_pow_alpha,q2_pow_delta,q2_pow_n


@app.cell(hide_code=True)
def _(BLUE, Figure, RED, WIDTH, mo, np, plain_axes, q2_pow_alpha, q2_pow_delta, q2_pow_n, q2_power, q2_summary, stats):
    _n,_delta,_alpha=q2_pow_n.value,q2_pow_delta.value,q2_pow_alpha.value
    _sigma=q2_summary['sd'];_crit=stats.t.ppf(1-_alpha/2,_n-1);_nc=_delta*np.sqrt(_n)/_sigma
    _power=float(q2_power(_n,_delta,_sigma,_alpha))
    # Distinguish the two distributions and their probability regions. Hatching
    # keeps the null tails identifiable even where they overlap the power fill.
    _green = '#4f8063'
    q2_pow_fig = Figure(figsize=(WIDTH, 4.6))
    _ax = q2_pow_fig.subplots()
    # Allow the plotted alternative to broaden as its noncentrality increases.
    # For heavy-tailed cases, the displayed window is finite; the probabilities
    # below always integrate the entire distribution.
    _upper = float(stats.nct.ppf(.99, _n-1, abs(_nc)))
    _lim = max(5, abs(_nc) + 4, _crit + 1,
               _upper if np.isfinite(_upper) else 0)
    _grid = np.unique(np.r_[np.linspace(-_lim, _lim, 850),
                            np.linspace(-_crit, _crit, 250),
                            np.linspace(-5, 5, 250),
                            np.linspace(_nc-5, _nc+5, 250),
                            -_crit, 0, _crit])
    _grid = _grid[np.abs(_grid) <= _lim]
    _f0 = stats.t.pdf(_grid, _n-1)
    _f1 = stats.nct.pdf(_grid if _nc >= 0 else -_grid, _n-1, abs(_nc))
    _alt_label = rf'Under alternative ($\mu_D={_delta}$ ms)'
    if not np.isfinite(_f1).all() or np.max(_f1) <= 0:
        # For extreme noncentrality, use simulated alternative density instead.
        # Probabilities in the table still come from the exact distribution.
        _rng=np.random.default_rng(9026)
        _alt=(_rng.standard_normal(20000)+_nc)/np.sqrt(_rng.chisquare(_n-1,20000)/(_n-1))
        _hist, _edges = np.histogram(_alt, bins=90, range=(-_lim, _lim), density=True)
        _f1 = np.interp(_grid, (_edges[:-1] + _edges[1:])/2, _hist, left=0, right=0)
        _alt_label = rf'Alternative ($\mu_D={_delta}$ ms; MC density)'

    _outside = np.abs(_grid) >= _crit
    _inside = np.abs(_grid) <= _crit
    _null_line, = _ax.plot(_grid, _f0, color=BLUE, lw=1.9, label=r'Under $H_0$', zorder=5)
    if _delta != 0:
        _alt_line, = _ax.plot(_grid, _f1, color=RED, lw=1.9, label=_alt_label, zorder=5)
        _beta_fill = _ax.fill_between(_grid, _f1, where=_inside, color=RED, alpha=.25,
                                      label=r'Type II error ($\beta$)', zorder=2)
        _power_fill = _ax.fill_between(_grid, _f1, where=_outside, color=_green, alpha=.38,
                                       label=r'Power ($1-\beta$)', zorder=2)
    _alpha_fill = _ax.fill_between(_grid, _f0, where=_outside, facecolor=BLUE,
                                   edgecolor=BLUE, alpha=.30, hatch='////', linewidth=.5,
                                   label=r'Type I error ($\alpha$)', zorder=3)
    _ax.axvline(0, color='#9a9a9a', ls='--', lw=.85, zorder=1)
    for _c in (-_crit, _crit):
        _ax.axvline(_c, color='#333333', ls=':', lw=1.1, zorder=4)
    _ax.set(xlabel='test statistic $T$', ylabel='density', xlim=(-_lim, _lim),
            ylim=(0, max(float(np.max(_f0)), float(np.max(_f1))) * 1.12))
    # Critical values are a separate row of axis annotations, so they never
    # collide with the normal numeric ticks (even for very large effects).
    for _c, _ha, _dx in [(-_crit, 'right', -3), (_crit, 'left', 3)]:
        _ax.annotate(f'{_c:+.3f}', xy=(_c, 0), xycoords=('data', 'axes fraction'),
                     xytext=(_dx, -19), textcoords='offset points', ha=_ha, va='top',
                     fontsize=10, color='#333333', annotation_clip=False)
    _ax.xaxis.labelpad = 25
    if _delta != 0:
        # Matplotlib fills legend columns top-to-bottom: two distribution lines
        # above their associated shaded probabilities, with power on the right.
        _handles = [_null_line, _alpha_fill, _alt_line, _beta_fill, _power_fill]
        _cols = 3
    else:
        _handles = [_null_line, _alpha_fill]
        _cols = 2
    _ax.legend(handles=_handles, fontsize=10, frameon=False, ncol=_cols,
               loc='lower center', bbox_to_anchor=(.5, 1.015), columnspacing=1.0,
               handlelength=2.2)
    plain_axes(_ax)
    q2_pow_fig.tight_layout()
    _prob_label = r'Power $K(\mu_D)=1-\beta$' if _delta != 0 else r'Rejection probability $K(0)$'
    _beta_label = f'{1-_power:.1%}' if _delta != 0 else '—'
    q2_pow_text=mo.md(f"Planning SD: **{_sigma:.2f} ms** · Type I error: **{_alpha:.1%}** · Type II error: **{_beta_label}** · {_prob_label}: **{_power:.1%}**")
    return q2_pow_fig,q2_pow_text


@app.cell(hide_code=True)
def _(mo,q2_pow_alpha,q2_pow_delta,q2_pow_fig,q2_pow_n,q2_pow_text):
    mo.accordion({'Simulation 4':mo.vstack([mo.hstack([q2_pow_n,q2_pow_delta,q2_pow_alpha],justify='start',gap=2,wrap=True),q2_pow_fig,q2_pow_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (e) **Design challenge.** How many participants would you recruit to detect a difference $\Delta=20$ ms with 80% power at 5% significance?

    Use the normal approximation (round up):
    $$n\ \gtrsim\ \left(\frac{(z_{0.975}+z_{0.80})S_n^D}{\Delta}\right)^2,\qquad z_{0.975}\approx1.96,\ z_{0.80}\approx0.84.$$

    Check the exact paired $t$-test power. Try $\Delta=5$ ms: how many more students would we need? Was our experiment large enough to detect 20 ms? What does this say about the decision in (b)?
    """)
    return


@app.cell(hide_code=True)
def _(mo,q2_summary):
    q2_plan_delta=mo.ui.slider(5,60,1,value=20,label='target difference (ms)',show_value=True)
    q2_plan_reveal=mo.ui.checkbox(label='Reveal minimum sample size',value=False)
    return q2_plan_delta,q2_plan_reveal


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, WIDTH, mo, np, plain_axes, q2_plan_delta, q2_plan_reveal, q2_power, q2_summary, stats):
    _sigma=q2_summary['sd'];_delta=q2_plan_delta.value;_alpha=.05;_goal=.8;_actual=q2_summary['n']
    _approx=max(2,int(np.ceil(((stats.norm.ppf(.975)+stats.norm.ppf(.8))*_sigma/_delta)**2)))
    _minimum=None
    if float(q2_power(20000,_delta,_sigma,_alpha))>=_goal:
        _low,_high=2,20000
        while _low<_high:
            _mid=(_low+_high)//2
            if float(q2_power(_mid,_delta,_sigma,_alpha))>=_goal: _high=_mid
            else: _low=_mid+1
        _minimum=_low
    _end=min(20000,max(40,_actual*2,int((_minimum or 20000)*1.25)))
    _grid=np.unique(np.r_[np.arange(2,min(101,_end+1)),np.linspace(2,_end,200).astype(int),_actual]);_values=q2_power(_grid,_delta,_sigma,_alpha)
    _current=float(q2_power(_actual,_delta,_sigma,_alpha))
    q2_plan_fig=Figure(figsize=(WIDTH,3.6));_ax=q2_plan_fig.subplots()
    _ax.plot(_grid,_values,color=BLUE,lw=1.8,label='paired t-test power');_ax.axhline(_goal,color=RED,ls='--',label='target power');_ax.scatter([_actual],[_current],color=GREY,s=45,zorder=4,label=f'class n = {_actual}')
    if q2_plan_reveal.value and _minimum is not None:
        _ax.axvline(_minimum,color=RED,ls=':',lw=1);_ax.scatter([_minimum],[q2_power(_minimum,_delta,_sigma,_alpha)],color=RED,zorder=5,label=f'minimum n = {_minimum}')
    _ax.set(xlim=(2,_end),ylim=(0,1.04),xlabel='number of participants',ylabel='power');_ax.legend(fontsize=10,frameon=False,loc='lower right');plain_axes(_ax);q2_plan_fig.tight_layout()
    _current_label='>99.99%' if _current>.9999 else f'{_current:.2%}'
    _message=f'Estimated power at class size **n = {_actual}**: **{_current_label}** (planning SD {_sigma:.2f} ms).'
    if q2_plan_reveal.value:
        _message+=f'\n\nNormal approximation: **{_approx}** participants. ' + (f'Exact minimum participants: **{_minimum}**; achieved power: **{float(q2_power(_minimum,_delta,_sigma,_alpha)):.2%}**.' if _minimum is not None else 'Target not reached within 20,000 participants.')
        if _minimum is not None:
            _message+=f' Additional participants needed: **{max(0,_minimum-_actual)}**.'
    q2_plan_text=mo.md(_message)
    return q2_plan_fig,q2_plan_text


@app.cell(hide_code=True)
def _(mo,q2_plan_delta,q2_plan_fig,q2_plan_reveal,q2_plan_text):
    mo.accordion({'Simulation 5':mo.vstack([mo.hstack([q2_plan_delta,mo.md("α = 5% · target power = 80%")],justify='start',gap=2,wrap=True),q2_plan_reveal,q2_plan_fig,q2_plan_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Question 3

    **The prediction trap.** Engineers want to predict a car's braking distance $Y$ (m) from its initial speed $X$ (km/h). Here are five synthetic measurements (excluding reaction distance).

    | Speed $x_i$ (km/h) | 20 | 30 | 40 | 50 | 60 |
    |:--|--:|--:|--:|--:|--:|
    | Distance $y_i$ (m) | 4 | 9 | 16 | 25 | 36 |

    (a) **Work in pairs.** Find the least-squares predictor $\hat\ell_n(x)=\hat\alpha_n x+\hat\beta_n$.

    - **Student A:** calculate $M_n^X$, $M_n^Y$, $(S_n^X)^2$ and $S_n^{XY}$. Find $\hat\alpha_n$ and $\hat\beta_n$.
    - **Student B:** using the fitted coefficients from A, compute the residuals, RSS, TSS and $R^2=1-\mathrm{RSS}/\mathrm{TSS}$.

    Check your results.
    """)
    return


@app.cell(hide_code=True)
def _(np):
    q3_x = np.array([20., 30., 40., 50., 60.])
    q3_y = np.array([4., 9., 16., 25., 36.])

    def q3_fit(x, y):
        x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
        mx, my = x.mean(), y.mean()
        sx2 = np.var(x, ddof=1)
        sy2 = np.var(y, ddof=1)
        sxy = np.sum((x-mx)*(y-my))/(len(x)-1)
        a = sxy/sx2
        b = my-a*mx
        residual = y-(a*x+b)
        rss = np.sum(residual**2)
        tss = np.sum((y-my)**2)
        return dict(a=a, b=b, mx=mx, my=my, sx2=sx2, sy2=sy2, sxy=sxy,
                    residual=residual, rss=rss, tss=tss, r2=1-rss/tss if tss>0 else np.nan)

    q3_fit_base = q3_fit(q3_x, q3_y)
    return q3_fit, q3_fit_base, q3_x, q3_y


@app.cell(hide_code=True)
def _(mo):
    q3_a = mo.ui.slider(0.0, 1.4, .05, value=.6, label=r'$a$', show_value=True)
    q3_b = mo.ui.slider(-35, 15, 1, value=-5, label=r'$b$', show_value=True)
    q3_reveal_fit = mo.ui.checkbox(label='Reveal least-squares fit and calculations', value=False)
    return q3_a, q3_b, q3_reveal_fit


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, WIDTH, mo, np, plain_axes, q3_a, q3_b, q3_fit_base, q3_reveal_fit, q3_x, q3_y):
    _s = q3_fit_base
    _a, _b = q3_a.value, q3_b.value
    _grid = np.linspace(20, 60, 100)
    _pred = _a*q3_x+_b
    _rss = np.sum((q3_y-_pred)**2)
    q3_fit_fig = Figure(figsize=(WIDTH, 3.65))
    _ax = q3_fit_fig.subplots()
    _ax.scatter(q3_x, q3_y, color=BLUE, s=36, zorder=4, label='observations')
    _ax.plot(_grid, _a*_grid+_b, color=RED, lw=1.8, label='your line')
    _ax.vlines(q3_x, np.minimum(_pred,q3_y), np.maximum(_pred,q3_y), color=RED, alpha=.65, lw=1.1, ls=':')
    if q3_reveal_fit.value:
        _ax.plot(_grid, _s['a']*_grid+_s['b'], color='#4f8063', lw=2, ls='--', label='least-squares line')
    _ax.set(xlabel='speed (km/h)', ylabel='braking distance (m)', xlim=(17,63))
    _ax.legend(frameon=False, fontsize=10, loc='best'); plain_axes(_ax); q3_fit_fig.tight_layout()
    _text = f"Your line: **y = {_a:.2f}x {_b:+.0f}** · RSS = **{_rss:.2f} m²**."
    if q3_reveal_fit.value:
        _text += f"""\n\n| Statistic | Value |
|:--|--:|
| Mean speed | {_s['mx']:.2f} |
| Mean distance | {_s['my']:.2f} |
| Sample variance of speed | {_s['sx2']:.2f} |
| Sample covariance | {_s['sxy']:.2f} |
| Fitted slope | {_s['a']:.2f} |
| Fitted intercept | {_s['b']:.2f} |
| RSS | {_s['rss']:.2f} |
| TSS | {_s['tss']:.2f} |
| R² | {_s['r2']:.6f} |"""
    q3_fit_text = mo.md(_text)
    return q3_fit_fig, q3_fit_text


@app.cell(hide_code=True)
def _(mo, q3_a, q3_b, q3_fit_fig, q3_fit_text, q3_reveal_fit):
    mo.accordion({'Simulation 6': mo.vstack([
        mo.md('Adjust the slope and intercept to minimize RSS. The dotted segments are residuals of your line.'),
        mo.hstack([q3_a, q3_b], justify='start', gap=2, wrap=True),
        q3_fit_fig, q3_fit_text, q3_reveal_fit,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) **Make a prediction.** Predict the braking distance at 100 km/h, then reveal the benchmark.

    Is a high $R^2$ sufficient evidence that extrapolation is reliable?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    q3_speed = mo.ui.slider(20, 120, 5, value=100, label='speed (km/h)', show_value=True)
    q3_truth = mo.ui.checkbox(label='Reveal idealized braking model', value=False)
    return q3_speed, q3_truth


@app.cell(hide_code=True)
def _(BLUE, Figure, LIGHT, RED, WIDTH, mo, np, plain_axes, q3_fit_base, q3_speed, q3_truth, q3_x, q3_y):
    _s, _v = q3_fit_base, q3_speed.value
    _a, _b = _s['a'], _s['b']
    _inside = np.linspace(20,60,100); _outside = np.linspace(60,120,150)
    _pred = _a*_v+_b; _true = .01*_v**2
    q3_pred_fig = Figure(figsize=(WIDTH,3.9)); _ax = q3_pred_fig.subplots()
    _ax.axvspan(20,60,color=LIGHT,alpha=.65,label='observed range')
    _ax.scatter(q3_x,q3_y,color=BLUE,s=32,zorder=5,label='observations')
    _ax.plot(_inside,_a*_inside+_b,color=BLUE,lw=1.9,label='least-squares line')
    _ax.plot(_outside,_a*_outside+_b,color=BLUE,lw=1.9,ls='--',label='extrapolation')
    _ax.scatter([_v],[_pred],color=BLUE,marker='D',s=48,zorder=6)
    if q3_truth.value:
        _grid=np.linspace(20,120,200)
        _ax.plot(_grid,.01*_grid**2,color=RED,lw=2,label=r'benchmark $0.01x^2$')
        _ax.vlines(_v,min(_pred,_true),max(_pred,_true),color=RED,ls=':',lw=2)
        _ax.scatter([_v],[_true],color=RED,marker='D',s=48,zorder=6)
    _ax.set(xlim=(17,123),ylim=(0,155),xlabel='speed (km/h)',ylabel='braking distance (m)')
    _ax.legend(frameon=False,fontsize=10,loc='upper left');plain_axes(_ax);q3_pred_fig.tight_layout()
    _text=f"Linear prediction at **{_v} km/h**: **{_pred:.1f} m**. Training $R^2$ = **{_s['r2']:.4f}**."
    if q3_truth.value:
        _text+=f"\n\nIdealized benchmark: **{_true:.1f} m** · Absolute error: **{abs(_true-_pred):.1f} m**."
    q3_pred_text=mo.md(_text)
    return q3_pred_fig,q3_pred_text


@app.cell(hide_code=True)
def _(mo,q3_pred_fig,q3_pred_text,q3_speed,q3_truth):
    mo.accordion({'Simulation 7':mo.vstack([q3_speed,q3_truth,q3_pred_fig,q3_pred_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) **Diagnose the model.** Plot $\varepsilon_i=y_i-\hat\ell_n(x_i)$ against $x_i$. Verify $\sum_i\varepsilon_i=0$. Is there a systematic pattern?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    q3_reveal_residuals=mo.ui.checkbox(label="Reveal Figure B", value=False)
    q3_reveal_residuals
    return (q3_reveal_residuals,)


@app.cell(hide_code=True)
def _(Figure, GREY, RED, WIDTH, mo, plain_axes, q3_fit_base, q3_reveal_residuals, q3_x):
    mo.stop(not q3_reveal_residuals.value)
    _r=q3_fit_base['residual']
    _fig=Figure(figsize=(WIDTH,2.8)); _ax=_fig.subplots()
    _ax.axhline(0,color=GREY,ls='--',lw=1.1)
    _ax.vlines(q3_x,0,_r,color=RED,alpha=.55,lw=1.1)
    _ax.scatter(q3_x,_r,color=RED,s=40,zorder=4)
    _ax.set(xlim=(17,63),ylim=(-2.6,2.6),xticks=q3_x,xlabel='speed (km/h)',ylabel='residual (m)')
    plain_axes(_ax);_fig.tight_layout()
    mo.vstack([_fig,mo.md('Residuals (m): **'+', '.join(f'{v:+.0f}' for v in _r)+f'**. Sum: **{_r.sum():.2f} m**.')])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) **Improve the predictor.** Use Model A from (a) and Model B with $Z=X^2$. Compare the two fits in the simulation.

    Compare training $R^2$, predictions at 100 km/h and test MSE. Increase $n$ and noise. Which model removes the systematic residual pattern?
    """)
    return


@app.cell(hide_code=True)
def _(mo,repeat_button):
    q3_noise=mo.ui.slider(0,5,.5,value=0,label=r'noise SD $\sigma$ (m)',show_value=True)
    q3_n=mo.ui.slider(steps=[5,10,20,50,100],value=5,label='$n$',show_value=True)
    q3_train_max=mo.ui.slider(40,80,10,value=60,label='maximum training speed (km/h)',show_value=True)
    q3_repeat=repeat_button()
    return q3_n,q3_noise,q3_repeat,q3_train_max


@app.cell(hide_code=True)
def _(BLUE, Figure, LIGHT, RED, WIDTH, mo, np, plain_axes, q3_fit, q3_n, q3_noise, q3_repeat, q3_train_max):
    _n,_sd,_upper=q3_n.value,q3_noise.value,q3_train_max.value
    _rng=np.random.default_rng(3326+q3_repeat.value)
    # Controlled speed design; only the measurement errors are random.
    _x=np.linspace(20,_upper,_n); _y=.01*_x**2+_sd*_rng.standard_normal(_n)
    _a=q3_fit(_x,_y); _b=q3_fit(_x**2,_y)
    # Independent higher-speed test observations, same for both fitted models.
    _test_x=np.linspace(_upper+5,120,30)
    _test_y=.01*_test_x**2+_sd*_rng.standard_normal(len(_test_x))
    _pred_a=_a['a']*_test_x+_a['b'];_pred_b=_b['a']*_test_x**2+_b['b']
    _ma=np.mean((_test_y-_pred_a)**2);_mb=np.mean((_test_y-_pred_b)**2)
    _v=np.linspace(20,120,300)
    _green='#4f8063'
    q3_compare_fig=Figure(figsize=(WIDTH,5.65))
    _gs=q3_compare_fig.add_gridspec(2,2,height_ratios=[2,1],hspace=.6,wspace=.2)
    _ax=q3_compare_fig.add_subplot(_gs[0,:])
    _res_a=q3_compare_fig.add_subplot(_gs[1,0])
    _res_b=q3_compare_fig.add_subplot(_gs[1,1],sharex=_res_a,sharey=_res_a)
    _ax.axvspan(20,_upper,color=LIGHT,alpha=.65,label='training range')
    _ax.scatter(_x,_y,color=BLUE,s=24,alpha=.8,label='training data',zorder=4)
    _ax.scatter(_test_x,_test_y,facecolors='none',edgecolors='#777777',s=18,alpha=.7,label='test data')
    _ax.plot(_v,_a['a']*_v+_a['b'],color=BLUE,lw=1.8,label='linear in speed')
    _ax.plot(_v,_b['a']*_v**2+_b['b'],color=_green,lw=1.8,label='linear in squared speed')
    _ax.set(xlabel='speed (km/h)',ylabel='braking distance (m)',xlim=(17,123))
    _ax.legend(frameon=False,fontsize=9,ncol=2,loc='upper left')
    # Split residuals into aligned panels with a common scale, avoiding overplotting.
    # The dashed curve shows the systematic residual pattern without noise.
    _clean_fit=q3_fit(_x,.01*_x**2)
    _rg=np.linspace(20,_upper,150)
    _reference=.01*_rg**2-(_clean_fit['a']*_rg+_clean_fit['b'])
    _rmax=max(.5,float(np.max(np.abs(np.r_[_a['residual'],_b['residual'],_reference]))))*1.13
    for _res,_fit,_color,_title in [(_res_a,_a,BLUE,'A: speed'),(_res_b,_b,_green,'B: squared speed')]:
        _res.axhline(0,color='#9a9a9a',ls=':',lw=1)
        _res.scatter(_x,_fit['residual'],color=_color,s=15,alpha=.7,zorder=3)
        _res.set(xlim=(19,_upper+1),ylim=(-_rmax,_rmax),xlabel='training speed (km/h)',title=_title)
        _res.title.set_fontsize(11)
        plain_axes(_res)
    _res_a.plot(_rg,_reference,color=BLUE,ls='--',lw=1.3,label='noise-free pattern')
    _res_a.legend(frameon=False,fontsize=8,loc='best')
    _res_a.set_ylabel('residual (m)')
    _res_b.tick_params(labelleft=False)
    plain_axes(_ax)
    q3_compare_fig.subplots_adjust(left=.12,right=.98,bottom=.10,top=.97,hspace=.68,wspace=.19)
    q3_compare_text=mo.md(f"""| Quantity | Model A: speed | Model B: squared speed |
|:--|--:|--:|
| Slope | {_a['a']:.5f} | {_b['a']:.5f} |
| Intercept (m) | {_a['b']:.3f} | {_b['b']:.3f} |
| Training R² | {_a['r2']:.4f} | {_b['r2']:.4f} |
| Prediction at 100 km/h (m) | {_a['a']*100+_a['b']:.2f} | {_b['a']*10000+_b['b']:.2f} |
| Higher-speed test MSE (m²) | {_ma:.3f} | {_mb:.3f} |""")
    return q3_compare_fig,q3_compare_text


@app.cell(hide_code=True)
def _(mo,q3_compare_fig,q3_compare_text,q3_n,q3_noise,q3_repeat,q3_train_max):
    mo.accordion({'Simulation 8':mo.vstack([
        mo.hstack([q3_n,q3_noise,q3_train_max,q3_repeat],justify='start',gap=2,wrap=True),
        q3_compare_fig,q3_compare_text,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Discuss together:** What is the difference between the best linear predictor and the best predictor? Why is training $R^2$ not enough to judge a model's predictive reliability?
    """)
    return


if __name__ == '__main__':
    app.run()
