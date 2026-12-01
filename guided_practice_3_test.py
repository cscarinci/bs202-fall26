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
app = marimo.App(width="medium", app_title="BS202 · Guided Practice 3", css_file="guided_practice_3_test.css")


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
        <b>Section</b><span>Questions 1–3</span><b>Instructor</b><span>Professor Scarinci</span>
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

    (a) **Work in pairs.** Estimate the departure interval from the same sample of waiting times.

    - Student A: derive the maximum likelihood estimator $\hat\theta_{\mathrm{ML}}$.
    - Student B: derive the method of moments estimator $\hat\theta_{\mathrm{MM}}$.

    Compare your estimates. Can either estimate be smaller than a waiting time you actually observed? Can either exceed the true interval?
    """)
    return


@app.cell(hide_code=True)
def _(mo, repeat_button):
    q1_sample_n = mo.ui.slider(steps=[3, 5, 10, 20], value=5, label="$n$", show_value=True)
    q1_sample_repeat = repeat_button()
    q1_sample_est = mo.ui.checkbox(label="Show estimators", value=False)
    q1_sample_truth = mo.ui.checkbox(label="Reveal the true interval", value=False)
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
        _ax.axvline(_ml, color=BLUE, lw=1.8, label=r"$\hat\theta_{\mathrm{ML}}$")
        _ax.axvline(_mm, color=RED, lw=1.8, ls="--", label=r"$\hat\theta_{\mathrm{MM}}$")
    if q1_sample_truth.value:
        _ax.axvline(THETA, color="black", lw=1.2, ls=":", label=r"$\theta$")
    if q1_sample_est.value or q1_sample_truth.value:
        _ax.legend(loc="upper center", ncol=3, fontsize=11, frameon=False)
    _ax.set(xlim=(0, 40), ylim=(-.35, .65), yticks=[], xlabel="waiting time (min)")
    _ax.spines["left"].set_visible(False)
    plain_axes(_ax)
    q1_sample_fig.tight_layout()
    _values = ", ".join(f"{x:.3f}" for x in _x[:20])
    if _n > 20:
        _values += f", … (first 20 of {_n})"
    _lines = [f"**Waiting times (min):** {_values}"]
    if q1_sample_est.value:
        _lines.append(f"ML: **{_ml:.3f} min** &nbsp;&nbsp; MM: **{_mm:.3f} min**")
        if _mm < _ml:
            _lines.append("The MM estimate is smaller than the largest observed waiting time.")
    if q1_sample_truth.value:
        _lines.append(f"True interval: **{THETA:g} min**")
    q1_sample_text = mo.md("\n\n".join(_lines))
    return q1_sample_fig, q1_sample_text


@app.cell(hide_code=True)
def _(mo, q1_sample_est, q1_sample_fig, q1_sample_n, q1_sample_repeat, q1_sample_text, q1_sample_truth):
    mo.accordion({"Simulation 1": mo.vstack([
        mo.md("Each dot is one passenger's waiting time. Compute your estimates before revealing them."),
        mo.hstack([q1_sample_n, q1_sample_repeat], justify="start", gap=2, wrap=True),
        mo.hstack([q1_sample_est, q1_sample_truth], justify="start", gap=2, wrap=True),
        q1_sample_fig, q1_sample_text,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) Which estimator would you choose if accuracy were measured by mean squared error? Write down a prediction **before opening the simulation**. Repeat the experiment with different sample sizes.

    $$\operatorname{MSE}(\hat\theta)=E[(\hat\theta-\theta)^2]=\operatorname{Var}(\hat\theta)+\operatorname{Bias}(\hat\theta)^2.$$

    Which estimator is centred at $\theta$? Which has smaller MSE? Are the answers necessarily the same?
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
    q1_mc_table = readout("""|  | ML | MM |
|:--|--:|--:|
| Mean estimate (min) | %.3f | %.3f |
| Bias (min) | %+.3f | %+.3f |
| Variance (min²) | %.3f | %.3f |
| MSE (min²) | %.3f | %.3f |""" % (_ml.mean(), _mm.mean(), _ml.mean()-_theta, _mm.mean()-_theta, _ml.var(), _mm.var(), np.mean((_ml-_theta)**2), np.mean((_mm-_theta)**2)))
    return q1_mc_fig, q1_mc_table


@app.cell(hide_code=True)
def _(mo, q1_mc_fig, q1_mc_n, q1_mc_repeat, q1_mc_table, q1_mc_theta):
    mo.accordion({"Simulation 2": mo.vstack([
        mo.md(r"The histograms show $10\,000$ independent samples of size $n$. Both estimators use the same sample in each repetition. The table reports Monte Carlo estimates."),
        mo.hstack([q1_mc_n, q1_mc_theta, q1_mc_repeat], justify="start", gap=2, wrap=True),
        q1_mc_fig, q1_mc_table,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) Explain your observations mathematically. Let $Y=\max(X_1,\ldots,X_n)$.

    Student A: derive $F_Y(y)$ and use it to compute $E[Y]$ and $E[Y^2]$.

    Student B: compute $E[2M_n]$ and $\operatorname{Var}(2M_n)$, where $M_n=\frac1n\sum_{i=1}^n X_i$.

    Together, find the bias and MSE of both estimators. For which $n$ is the biased estimator more accurate in the MSE sense?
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

    What happens to their MSE when the sample size doubles? Which estimator would you recommend to the shuttle operator?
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
    for _curve, _m, _color, _ls, _label in zip(_curves, _current, (BLUE, RED, GREY), ("-", "--", "-."), ("ML", "MM", "Bias-corrected ML")):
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
| ML | %.6f |
| MM | %.6f |
| Bias-corrected ML | %.6f |
| MM / ML | %.3f |""" % (_ml, _mm, _bc, _mm / _ml))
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
    GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1CJ_Jmry4BZ9QPxwfODr6fLVxx82_oEdHArD98nmkMjQ/edit?gid=1195858776#gid=1195858776"  # verified test sheet; replace if using a separate classroom sheet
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
        frame = pd.read_csv(io.BytesIO(raw), dtype=str, encoding='utf-8-sig')
        frame.columns = [str(c).strip().lower() for c in frame.columns]
        required = ['pair_id', 'student', 'dominant', 'non_dominant']
        if not set(required).issubset(frame.columns):
            raise ValueError('Expected CSV headers: ' + ', '.join(required))
        frame = frame[required].copy()
        frame['pair_id'] = frame['pair_id'].str.strip().str.zfill(2)
        frame['student'] = frame['student'].str.strip().str.upper()
        valid_id = frame['pair_id'].isin([f'{i:02d}' for i in range(1, 13)]) & frame['student'].isin(['A', 'B'])
        if not valid_id.all():
            raise ValueError('Invalid Pair ID or Student label. Use pairs 01–12 and A/B.')
        if frame.duplicated(['pair_id', 'student']).any():
            raise ValueError('Duplicate participant IDs. Keep exactly one row for each student.')
        for column in ['dominant', 'non_dominant']:
            frame[column] = pd.to_numeric(frame[column], errors='coerce')
        good = np.isfinite(frame['dominant']) & np.isfinite(frame['non_dominant']) & (frame['dominant'] > 0) & (frame['non_dominant'] > 0)
        clean = frame.loc[good].sort_values(['pair_id','student']).reset_index(drop=True)
        clean['difference'] = clean['non_dominant'] - clean['dominant']
        return clean, int((~good).sum())
    return q2_clean_csv, q2_fetch_csv, q2_sheet_urls


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Question 2

    **Can we trust our experiment?** Is there a difference in mean reaction time between the dominant and non-dominant hand?

    (a) **Work in pairs.** Use the same device and input method throughout your pair's experiment. Practise once per hand, then record **one valid trial per hand per student**. Student A starts with the dominant hand; Student B starts with the non-dominant hand. Wait for the green signal and respond as quickly as possible. Repeat premature, interrupted or out-of-range trials (under 100 or over 1500 ms); do not repeat a valid trial to obtain a better score.

    Enter your four measurements (in ms) in your assigned two rows of the class spreadsheet. Do not enter names. Wait until the TA closes data collection before loading the class dataset.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    q2_reaction_html = r"""<!doctype html><html lang="en"><meta charset="utf-8"><style>
    *{box-sizing:border-box}body{font-family:Georgia,serif;color:#263b59;margin:8px;background:#fff}h3{font-size:17px;margin:4px 0 10px}button{font:inherit;cursor:pointer}#arena{display:block;width:100%;height:115px;border:1px solid #3f5f8f;border-radius:4px;background:#e3ebf4;color:#263b59;font-size:20px;touch-action:manipulation}#arena:focus-visible{outline:3px solid #111;outline-offset:2px}#reset{background:white;border:1px solid #9a9a9a;color:#263b59;padding:5px 10px;border-radius:4px}p{font-size:14px;line-height:1.3;margin:8px 0}#result{font-weight:bold;font-size:17px;min-height:25px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #d7dce3;padding:5px;text-align:center}select{font:inherit;font-size:14px;margin:0 5px 7px}label{font-size:14px}</style>
    <h3>Reaction time laboratory</h3>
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
async def _(GOOGLE_SHEET_URL, USE_SYNTHETIC_DATA, mo, q2_clean_csv, q2_fetch_csv, q2_load, q2_sheet_urls):
    import hashlib as _hashlib
    from datetime import datetime as _datetime, timezone as _timezone
    mo.stop(not q2_load.value, mo.md("Load the dataset after the TA confirms that collection is complete."))
    try:
        if USE_SYNTHETIC_DATA:
            # Embed the fallback so it is available even in the browser filesystem.
            _raw = b'pair_id,student,dominant,non_dominant\n01,A,240,265\n01,B,280,285\n02,A,256,249\n02,B,231,248\n03,A,270,282\n03,B,295,313\n04,A,245,268\n04,B,272,263\n05,A,310,324\n05,B,233,248\n06,A,292,296\n06,B,255,273\n07,A,265,281\n07,B,215,247\n08,A,286,279\n08,B,304,338\n09,A,246,256\n09,B,226,238\n10,A,263,284\n10,B,290,306\n11,A,252,237\n11,B,277,285\n12,A,241,260\n12,B,285,274\n'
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
    _status = mo.md(f"**Loaded from:** {q2_data_label}  \n**Participants:** {len(class_df)}/24 · **Excluded incomplete/invalid rows:** {q2_excluded}  \n**Snapshot:** `{q2_snapshot}` · {q2_loaded_at}")
    mo.vstack([_status, mo.md("All pairs should have the same snapshot ID. If fewer than 24 rows are valid, confirm with the TA before proceeding.").callout(kind="warn") if len(class_df)!=24 else mo.md("All 24 participant records are present."), mo.ui.table(class_df.drop(columns="difference"), selection=None)])
    return class_df, q2_data_label, q2_snapshot


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) **Analyse the class data.** Let $X_i$ and $Y_i$ denote the dominant and non-dominant reaction times of student $i$. Define $D_i=Y_i-X_i$.

    Student A: express $E[D_i]$ and $\operatorname{Var}(D_i)$ in terms of the means, variances and covariance of $X_i,Y_i$. Calculate $M_n^D$ and $S_n^D$ from the class data.

    Student B: formulate $H_0,H_1$ and derive the paired $t$-statistic for testing equality of the means. State the null distribution and the rejection region for $\alpha=5\%$.

    Together, compute the observed statistic and $p$-value. Interpret the decision in context. Assume independent, approximately normal participant differences for this model-based analysis. Why is $n$ the number of students rather than the number of measurements?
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
        # The opposite tail is bounded by Phi(-noncentrality). Some SciPy
        # versions return NaN there for large noncentrality; it is negligible.
        left = np.where(np.isnan(left) & (noncentrality >= 8), 0.0, left)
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
def _(class_df, mo, q2_data_fig, q2_test_fig, q2_test_text):
    mo.accordion({'Class data and visualisation': mo.vstack([mo.ui.table(class_df, selection=None),q2_data_fig]), 'Check your calculations': mo.vstack([q2_test_text,q2_test_fig])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) **Does sample size change our conclusion?** Student A draws a random subset of five participants; Student B uses the full class dataset. Apply the same test. Repeat the random selection. Does a larger observed difference always yield a smaller $p$-value?

    Now compare these two hypothetical independent studies (summary statistics of paired differences):

    | | Study A | Study B |
    |:--|--:|--:|
    | $n$ | 9 | 900 |
    | $M_n^D$ (ms) | 30 | 6 |
    | $S_n^D$ (ms) | 60 | 60 |

    Calculate $t$ and $p$ in each study. Which difference is larger? Which has stronger statistical evidence? Explain the role of $n$.
    """)
    return


@app.cell(hide_code=True)
def _(class_df, mo, repeat_button):
    mo.stop(len(class_df)<6, mo.md('At least six valid participants are needed for the subsampling activity.'))
    q2_sub_n=mo.ui.slider(2,len(class_df)-1,1,value=min(5,len(class_df)-1),label='subsample size',show_value=True)
    q2_sub_repeat=repeat_button()
    return q2_sub_n,q2_sub_repeat


@app.cell(hide_code=True)
def _(BLUE, Figure, RED, WIDTH, class_df, mo, np, plain_axes, q2_sub_n, q2_sub_repeat, q2_summary, q2_t_summary):
    _rng=np.random.default_rng(247+q2_sub_repeat.value)
    _idx=_rng.permutation(len(class_df))[:q2_sub_n.value]
    _sub=class_df.iloc[_idx]
    _a=q2_summary
    q2_sub_fig=Figure(figsize=(WIDTH,2.6));_ax=q2_sub_fig.subplots()
    _d=class_df['difference'].to_numpy()
    _ax.scatter(_d,np.zeros(len(_d)),color=BLUE,alpha=.45,label='full class')
    _ax.scatter(_sub['difference'],np.ones(len(_idx)),color=RED,alpha=.8,label='random subset')
    _ax.axvline(0,color='black',ls=':',lw=1);_ax.set(yticks=[0,1],yticklabels=['Full class','Subset'],ylim=(-.5,1.5),xlabel='paired difference (ms)');plain_axes(_ax);q2_sub_fig.tight_layout()
    try:
        _b=q2_t_summary(_sub['difference'])
        q2_sub_text=mo.md(f"""| | Random subset | Full class |
|:--|--:|--:|
| $n$ | {_b['n']} | {_a['n']} |
| Mean (ms) | {_b['mean']:.2f} | {_a['mean']:.2f} |
| SD (ms) | {_b['sd']:.2f} | {_a['sd']:.2f} |
| $t$ | {_b['t']:.3f} | {_a['t']:.3f} |
| $p$ | {_b['p']:.5g} | {_a['p']:.5g} |
| Decision at 5% | {'Reject' if _b['p']<=.05 else 'Do not reject'} | {'Reject' if _a['p']<=.05 else 'Do not reject'} |""")
    except ValueError as _error:
        q2_sub_text=mo.md(str(_error)).callout(kind='warn')
    return q2_sub_fig,q2_sub_text


@app.cell(hide_code=True)
def _(mo,q2_sub_fig,q2_sub_n,q2_sub_repeat,q2_sub_text):
    mo.accordion({'Simulation 4':mo.vstack([mo.md('Subsets are sampled without replacement. This illustrates variability within the observed class, not independent population replications.'),mo.hstack([q2_sub_n,q2_sub_repeat],justify='start',gap=2,wrap=True),q2_sub_fig,q2_sub_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) **Can we miss a real effect?** Model future independent participant differences as $D_i\sim\mathcal N(\mu_D,\sigma_D^2)$. Use the class sample SD as a planning estimate of $\sigma_D$; the true mean difference is a hypothetical input, not the observed class mean.

    Predict how the probability of rejecting $H_0$ changes with $n$, $\mu_D$ and $\alpha$. Run the simulation. What happens to Type I and Type II errors when $\alpha$ decreases? Explain using the rejection region and the power function $K(\mu_D)=P_{\mu_D}(T\in R_\alpha)$.
    """)
    return


@app.cell(hide_code=True)
def _(mo,q2_summary,repeat_button):
    q2_pow_n=mo.ui.slider(2,200,1,value=min(200,q2_summary['n']),label='$n$',show_value=True)
    q2_pow_delta=mo.ui.slider(-60,60,1,value=20,label=r'true $\mu_D$ (ms)',show_value=True)
    q2_pow_alpha=mo.ui.radio(options={'1%':.01,'5%':.05,'10%':.10},value='5%',label=r'$\alpha$',inline=True)
    q2_pow_repeat=repeat_button()
    return q2_pow_alpha,q2_pow_delta,q2_pow_n,q2_pow_repeat


@app.cell(hide_code=True)
def _(BLUE, Figure, RED, WIDTH, mo, np, plain_axes, q2_pow_alpha, q2_pow_delta, q2_pow_n, q2_pow_repeat, q2_power, q2_summary, stats):
    _n,_delta,_alpha=q2_pow_n.value,q2_pow_delta.value,q2_pow_alpha.value
    _sigma=q2_summary['sd'];_crit=stats.t.ppf(1-_alpha/2,_n-1);_nc=_delta*np.sqrt(_n)/_sigma
    _rng=np.random.default_rng(9026+q2_pow_repeat.value); _r=10000
    # Exact sufficient-statistic simulation of the same paired t-test under the normal model.
    _den=np.sqrt(_rng.chisquare(_n-1,_r)/(_n-1));_z=_rng.standard_normal(_r)
    _null=_z/_den;_alt=(_z+_nc)/_den
    _emp0=np.mean(np.abs(_null)>=_crit);_emp1=np.mean(np.abs(_alt)>=_crit);_power=float(q2_power(_n,_delta,_sigma,_alpha))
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
    _region_note = (r'Blue hatched tails: Type I error. Red central area: Type II error. Green tails under the alternative: power.'
                    if _delta != 0 else r'At zero effect the alternative coincides with the null; only Type I error is shown.')
    q2_pow_text=mo.md(f"""{_region_note}

Planning SD: **{_sigma:.2f} ms** (estimated from class data). Probabilities include the full tails, beyond the plotted range.

| Quantity | Theoretical | Monte Carlo (10,000 experiments) |
|:--|--:|--:|
| Type I error | {_alpha:.1%} | {_emp0:.1%} |
| {_prob_label} | {_power:.1%} | {_emp1:.1%} |
| Type II error | {f'{1-_power:.1%}' if _delta!=0 else 'Not applicable'} | {f'{1-_emp1:.1%}' if _delta!=0 else 'Not applicable'} |

At zero effect, the rejection probability is the Type I error, not power against a false null. The model assumes independent normal differences; simulated experiments are not additional classroom observations.""")
    return q2_pow_fig,q2_pow_text


@app.cell(hide_code=True)
def _(mo,q2_pow_alpha,q2_pow_delta,q2_pow_fig,q2_pow_n,q2_pow_repeat,q2_pow_text):
    mo.accordion({'Simulation 5':mo.vstack([mo.hstack([q2_pow_n,q2_pow_delta,q2_pow_alpha,q2_pow_repeat],justify='start',gap=2,wrap=True),q2_pow_fig,q2_pow_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (e) **Design a better experiment.** Suppose that a difference of 20 ms is considered practically meaningful for this exercise. At significance level 5%, find the minimum number of participants needed for at least 80% power. Use the SD estimated from the class. Compare the required sample size with the actual class size. What does this tell us about a failure to reject $H_0$ in part (b)?
    """)
    return


@app.cell(hide_code=True)
def _(mo,q2_summary):
    q2_plan_delta=mo.ui.slider(5,60,1,value=20,label='target difference (ms)',show_value=True)
    q2_plan_alpha=mo.ui.radio(options={'1%':.01,'5%':.05,'10%':.10},value='5%',label=r'$\alpha$',inline=True)
    q2_plan_goal=mo.ui.radio(options={'80%':.8,'90%':.9},value='80%',label='target power',inline=True)
    q2_plan_reveal=mo.ui.checkbox(label='Reveal minimum sample size',value=False)
    return q2_plan_alpha,q2_plan_delta,q2_plan_goal,q2_plan_reveal


@app.cell(hide_code=True)
def _(BLUE, Figure, GREY, RED, WIDTH, mo, np, plain_axes, q2_plan_alpha, q2_plan_delta, q2_plan_goal, q2_plan_reveal, q2_power, q2_summary):
    _sigma=q2_summary['sd'];_delta=q2_plan_delta.value;_alpha=q2_plan_alpha.value;_goal=q2_plan_goal.value;_actual=q2_summary['n']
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
        _message+=f'\n\nMinimum participants: **{_minimum}**; achieved power: **{float(q2_power(_minimum,_delta,_sigma,_alpha)):.2%}**.' if _minimum is not None else '\n\nTarget not reached within 20,000 participants.'
    q2_plan_text=mo.md(_message+'\n\nThis is a prospective, model-based power estimate using a pilot SD, not evidence for or against the observed null hypothesis.')
    return q2_plan_fig,q2_plan_text


@app.cell(hide_code=True)
def _(mo,q2_plan_alpha,q2_plan_delta,q2_plan_fig,q2_plan_goal,q2_plan_reveal,q2_plan_text):
    mo.accordion({'Simulation 6':mo.vstack([mo.hstack([q2_plan_delta,q2_plan_alpha,q2_plan_goal],justify='start',gap=2,wrap=True),q2_plan_reveal,q2_plan_fig,q2_plan_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Question 3

    **The prediction trap.** Engineers want to predict a car's braking distance $Y$ (m) from its initial speed $X$ (km/h). Consider five synthetic measurements on a dry, level road under fixed braking conditions. Braking distance excludes the driver's reaction distance.

    | Speed $x_i$ (km/h) | 20 | 30 | 40 | 50 | 60 |
    |:--|--:|--:|--:|--:|--:|
    | Distance $y_i$ (m) | 4 | 9 | 16 | 25 | 36 |

    (a) **Work in pairs.** Find the least-squares predictor $\hat\ell_n(x)=\hat\alpha_n x+\hat\beta_n$.

    - Student A: calculate $M_n^X$, $M_n^Y$, $(S_n^X)^2$ and $S_n^{XY}$. Find $\hat\alpha_n$ and $\hat\beta_n$.
    - Student B: using the fitted coefficients from A, compute the residuals, RSS, TSS and $R^2=1-\mathrm{RSS}/\mathrm{TSS}$.

    Together, check your results. Would you trust this model if $R^2$ is close to 1?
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
    mo.accordion({'Simulation 7': mo.vstack([
        mo.md('Adjust the slope and intercept to minimize RSS. The dotted segments are residuals of your line.'),
        mo.hstack([q3_a, q3_b], justify='start', gap=2, wrap=True),
        q3_fit_fig, q3_fit_text, q3_reveal_fit,
    ])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) **Make a prediction.** Use your fitted line to predict the braking distance at 100 km/h. Record your answer before revealing the benchmark in the simulation. Compare the predictions inside and outside the observed speed range.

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
        _text+="\n\n" + r"""With constant deceleration magnitude $a_{\rm brake}$, mechanics gives $d=v^2/(2a_{\rm brake})$ when $v$ is in m/s. The synthetic benchmark uses $d=0.01x^2$ for $x$ in km/h. It is not a measured or universal road-safety prediction."""
    q3_pred_text=mo.md(_text)
    return q3_pred_fig,q3_pred_text


@app.cell(hide_code=True)
def _(mo,q3_pred_fig,q3_pred_text,q3_speed,q3_truth):
    mo.accordion({'Simulation 8':mo.vstack([q3_speed,q3_truth,q3_pred_fig,q3_pred_text])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) **Diagnose the model.** Plot the residuals $\varepsilon_i=y_i-\hat\ell_n(x_i)$ against $x_i$. Verify $\sum_i\varepsilon_i=0$. Are the residuals centred around zero throughout the range of speeds, or is there a systematic pattern? What does that suggest about the regression function $g(x)=E[Y\mid X=x]$?
    """)
    return


@app.cell(hide_code=True)
def _(Figure, GREY, RED, WIDTH, mo, plain_axes, q3_fit_base, q3_x):
    _r=q3_fit_base['residual']
    _fig=Figure(figsize=(WIDTH,2.8)); _ax=_fig.subplots()
    _ax.axhline(0,color=GREY,ls='--',lw=1.1)
    _ax.vlines(q3_x,0,_r,color=RED,alpha=.55,lw=1.1)
    _ax.scatter(q3_x,_r,color=RED,s=40,zorder=4)
    _ax.set(xlim=(17,63),ylim=(-2.6,2.6),xticks=q3_x,xlabel='speed (km/h)',ylabel='residual (m)')
    plain_axes(_ax);_fig.tight_layout()
    mo.accordion({'Figure B':mo.vstack([_fig,mo.md('Residuals (m): **'+', '.join(f'{v:+.0f}' for v in _r)+f'**. Sum: **{_r.sum():.2f} m**.')])})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) **Improve the predictor.** Keep the same least-squares method but use a different input variable.

    - Student A: fit $Y$ on $X$.
    - Student B: let $Z=X^2$ and fit $Y$ on $Z$.

    Compare your coefficients, $R^2$ and predicted distance at 100 km/h. Then add measurement noise and vary the number and range of training observations. Which model predicts better on an independent set of higher speeds? Does the answer always hold for every noisy sample?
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
    q3_compare_fig=Figure(figsize=(WIDTH,5.5));_ax,_res=q3_compare_fig.subplots(2,1,gridspec_kw={'height_ratios':[2,1]})
    _ax.axvspan(20,_upper,color=LIGHT,alpha=.65,label='training range')
    _ax.scatter(_x,_y,color=BLUE,s=24,alpha=.8,label='training data',zorder=4)
    _ax.scatter(_test_x,_test_y,facecolors='none',edgecolors='#777777',s=18,alpha=.7,label='test data')
    _ax.plot(_v,_a['a']*_v+_a['b'],color=BLUE,lw=1.8,label='linear in speed')
    _ax.plot(_v,_b['a']*_v**2+_b['b'],color=_green,lw=1.8,label='linear in squared speed')
    _ax.set(xlabel='speed (km/h)',ylabel='braking distance (m)',xlim=(17,123))
    _ax.legend(frameon=False,fontsize=9,ncol=2,loc='upper left')
    _res.axhline(0,color='#9a9a9a',ls=':',lw=1)
    _res.scatter(_x,_a['residual'],color=BLUE,s=24,label='linear in speed')
    _res.scatter(_x,_b['residual'],color=_green,marker='x',s=29,label='linear in squared speed')
    _res.set(xlabel='training speed (km/h)',ylabel='residual (m)')
    _res.legend(frameon=False,fontsize=9,loc='best')
    for _p in (_ax,_res):plain_axes(_p)
    q3_compare_fig.tight_layout()
    q3_compare_text=mo.md(f"""| Quantity | Model A: speed | Model B: squared speed |
|:--|--:|--:|
| Slope | {_a['a']:.5f} | {_b['a']:.5f} |
| Intercept (m) | {_a['b']:.3f} | {_b['b']:.3f} |
| Training R² | {_a['r2']:.4f} | {_b['r2']:.4f} |
| Prediction at 100 km/h (m) | {_a['a']*100+_a['b']:.2f} | {_b['a']*10000+_b['b']:.2f} |
| Higher-speed test MSE (m²) | {_ma:.3f} | {_mb:.3f} |

Test observations are independent of the training measurement errors and identical for both models. They are synthetic, not real road measurements. Large additive noise may produce negative simulated measurements.""")
    return q3_compare_fig,q3_compare_text


@app.cell(hide_code=True)
def _(mo,q3_compare_fig,q3_compare_text,q3_n,q3_noise,q3_repeat,q3_train_max):
    mo.accordion({'Simulation 9':mo.vstack([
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
