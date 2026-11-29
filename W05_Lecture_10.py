import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 10 · Guided Practice 1", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import math
    import sys

    import marimo as mo
    import numpy as np
    from matplotlib.figure import Figure
    from matplotlib.ticker import MaxNLocator

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, MaxNLocator, lk, math, mo, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(10, "Guided Practice 1")
    return


@app.cell(hide_code=True)
def _(math, np):
    # Probability models and grid helper used across the three questions
    def binomial_pmf(x, n, p):
        return math.comb(n, x) * p**x * (1 - p) ** (n - x) if 0 <= x <= n else 0.0

    def neg_binomial_pmf(y, r, p):
        return math.comb(y - 1, r - 1) * p**r * (1 - p) ** (y - r) if y >= r else 0.0

    def hypergeometric_pmf(x, N, K, n):
        return math.comb(K, x) * math.comb(N - K, n - x) / math.comb(N, n) if max(0, n - N + K) <= x <= min(K, n) else 0.0

    def neg_hypergeometric_pmf(y, N, K, r):
        return math.comb(y - 1, r - 1) * math.comb(N - y, K - r) / math.comb(N, K) if r <= y <= N - K + r else 0.0

    def poisson_pmf(x, mean):
        return math.exp(-mean + x * math.log(mean) - math.lgamma(x + 1)) if x >= 0 and mean > 0 else float(x == 0)

    def seat_open_probability(t, seats, rate):
        return sum(poisson_pmf(k, rate * t) for k in range(seats))

    def posterior(prevalence, sensitivity, specificity):
        a, b = prevalence * sensitivity, (1 - prevalence) * (1 - specificity)
        return a / (a + b)

    def population_grid(ax, groups, per_square, N=50, key=True):
        """groups: four (count, colour, label). The first two fill a block in the top-left corner;
        the rest fill the remaining cells in reading order. One square = per_square people."""
        from matplotlib.colors import to_rgb
        from matplotlib.patches import Rectangle

        q = [int(round(n / per_square)) for n, _, _ in groups]
        w = max(1, int(np.ceil((q[0] + q[1]) / N)))
        h = int(np.ceil((q[0] + q[1]) / w))
        idx = np.full((N, N), -1)
        for k, (r, c) in enumerate([(r, c) for r in range(h) for c in range(w)][: q[0] + q[1]]):
            idx[r, c] = 0 if k < q[0] else 1
        rest = [(r, c) for r in range(N) for c in range(N) if idx[r, c] < 0]
        for k, (r, c) in enumerate(rest):
            idx[r, c] = 2 if k < q[2] else 3
        rgb = np.array([to_rgb(colour) for _, colour, _ in groups])[idx]
        ax.imshow(rgb, interpolation="nearest", extent=(0, N, N, 0))
        ax.set_xticks(np.arange(0, N + 1), minor=True)
        ax.set_yticks(np.arange(0, N + 1), minor=True)
        ax.grid(which="minor", color="white", lw=0.4)
        ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.set_aspect("equal")
        if not key:
            ax.set_xlim(0, N)
            ax.set_ylim(N + 10, -0.5)
            return
        for i, (n, colour, label) in enumerate(groups):
            y = 3 + 7.5 * i
            ax.add_patch(Rectangle((N + 2, y - 1.1), 2.2, 2.2, facecolor=colour, edgecolor="black", lw=0.5))
            ax.text(N + 5.5, y, f"{n:,}".replace(",", "\u2009"), fontsize=12, va="center")
            ax.text(N + 5.5, y + 3.2, label, fontsize=12, va="center")
        ax.set_xlim(0, N + 36)
        ax.set_ylim(N + 5, -0.5)
        ax.set_aspect("equal")

    return binomial_pmf, hypergeometric_pmf, neg_binomial_pmf, neg_hypergeometric_pmf, population_grid, posterior, seat_open_probability


@app.cell(hide_code=True)
def _(lk, mo):
    # Controls for all interactive simulations
    t_prev = lk.slider(0.001, 0.5, step=0.001, value=0.01, label="prevalence $P(I)$")
    t_sens = lk.slider(0.5, 1.0, step=0.01, value=0.80, label="sensitivity")
    t_spec = lk.slider(0.80, 1.0, step=0.005, value=0.95, label="specificity")

    c_prev = lk.slider(0.001, 0.5, step=0.001, value=0.01, label="prevalence $P(I)$")
    c_sens = lk.slider(0.5, 1.0, step=0.01, value=0.80, label="sensitivity")
    c_spec = lk.slider(0.80, 1.0, step=0.005, value=0.95, label="specificity")

    d_prev = lk.slider(0.001, 0.5, step=0.001, value=0.01, label="prevalence $P(I)$")
    d_sens = lk.slider(0.5, 1.0, step=0.01, value=0.80, label="sensitivity")
    d_spec = lk.slider(0.80, 1.0, step=0.005, value=0.95, label="specificity")

    s_seed = mo.ui.number(value=2029, label="seed", step=1)
    z_sizes = mo.ui.text(value="20, 40, 200, 2000", label="$N$", full_width=False)
    z_seed = mo.ui.number(value=2029, label="seed", step=1)

    a_cut = lk.slider(1, 45, step=1, value=30, label="$t$")
    a_seed = mo.ui.number(value=2029, label="seed", step=1)
    return a_cut, a_seed, c_prev, c_sens, c_spec, d_prev, d_sens, d_spec, s_seed, t_prev, t_sens, t_spec, z_seed, z_sizes


@app.cell(hide_code=True)
def _(lk):
    # module: q1
    # section
    lk.section("Diagnostic testing and Bayes' rule")
    return


@app.cell(hide_code=True)
def _(Figure, lk, population_grid, t_prev, t_sens, t_spec):
    # Q1(a)-(b) figure: 2x2 population grids comparing base scenario and +0.04 increases
    from matplotlib.patches import Patch as _Patch

    _pop, _step, _N = 10000, 0.04, 50
    _per = _pop / _N**2
    _base = dict(prevalence=t_prev.value, sensitivity=t_sens.value, specificity=t_spec.value)

    def _val(v):
        return "1" if v >= 1 else f"{v:.3f}".rstrip("0").ljust(4, "0")

    def _p3(v):
        return "1" if v == 1 else f"{v:.3f}"

    _groups = [(lk.BLUE, "infected, positive"), (lk.ORANGE, "infected, negative"), (lk.RED, "not infected, positive"), (lk.LIGHT, "not infected, negative")]
    q1_grid_fig = Figure(figsize=(lk.FULL, 8.9), layout="constrained")
    for _ax, _changed in zip(q1_grid_fig.subplots(2, 2).ravel(), [None, "prevalence", "sensitivity", "specificity"]):
        _s = dict(_base)
        _capped = False
        if _changed:
            _capped = _s[_changed] + _step > 1
            _s[_changed] = min(1, _s[_changed] + _step)
        _ninf = round(_s["prevalence"] * _pop)
        _tp = round(_ninf * _s["sensitivity"])
        _fn = _ninf - _tp
        _fp = round((_pop - _ninf) * (1 - _s["specificity"]))
        _tn = _pop - _tp - _fn - _fp
        population_grid(_ax, [(_n, _c, _l) for _n, (_c, _l) in zip((_tp, _fn, _fp, _tn), _groups)], _per, _N, key=False)
        _ratio = _p3(_tp / (_tp + _fp)) if _tp + _fp else None
        _ax.set_title("base scenario" if not _changed else f"{_changed} increased to {_val(_s[_changed])}" + (" (maximum)" if _capped else ""), fontsize=13, loc="left")
        _ax.text(0, _N + 1.5, f"positive: {_tp:,} infected + {_fp:,} not infected = {_tp + _fp:,}".replace(",", "\u2009"), fontsize=11, va="top")
        _ax.text(0, _N + 6, f"$P(I\\,|\\,{{+}}) = {_ratio}$" if _ratio else "need a positive test", fontsize=11, va="top")
    q1_grid_fig.legend(handles=[_Patch(facecolor=_c, edgecolor="black", lw=0.5, label=_l) for _c, _l in _groups], loc="outside upper left", ncol=2, frameon=False, fontsize=12, handlelength=1.0, handleheight=1.0, columnspacing=2.5)
    q1_grid_fig.get_layout_engine().set(h_pad=0.15)
    return (q1_grid_fig,)


@app.cell(hide_code=True)
def _(Figure, c_prev, c_sens, c_spec, lk, np, posterior):
    # Q1(b)-(c) figure: posterior curves with +0.04 shift markers
    from matplotlib.ticker import FuncFormatter as _FuncFormatter

    _base = dict(prevalence=c_prev.value, sensitivity=c_sens.value, specificity=c_spec.value)
    _step = 0.04

    def _val(v):
        return "1" if v >= 1 else f"{v:.3f}".rstrip("0").ljust(4, "0")

    def _p3(v):
        return "1" if v == 1 else f"{v:.3f}"

    def _post(**kw):
        _s = {**_base, **kw}
        return posterior(**_s) if _s["sensitivity"] > 0 or _s["specificity"] < 1 else float("nan")

    q1_curve_fig = Figure(figsize=(lk.FULL, 2.7), layout="constrained")
    q1_curve_fig.get_layout_engine().set(wspace=0.08)
    _grids = [("prevalence", np.logspace(-3, np.log10(0.7), 300)), ("sensitivity", np.linspace(0.5, 1, 300)), ("specificity", np.linspace(0.80, 1, 300))]
    q1_curve_rows = [("base scenario (black)", f"$P(I \\mid +) = {_p3(_post())}$")]
    for _ax, (_name, _grid) in zip(q1_curve_fig.subplots(1, 3, sharey=True), _grids):
        _curve = [_post(**{_name: v}) for v in _grid]
        _ax.plot(_grid, _curve, color=lk.BLUE, lw=1.4)
        _v = min(1, _base[_name] + _step)
        _ax.plot([_v], [_post(**{_name: _v})], "o", color=lk.RED, ms=5, zorder=4)
        _ax.plot([_base[_name]], [_post()], "o", color="black", ms=5, zorder=5)
        _ax.set_xlabel(_name, fontsize=13)
        _ax.set_ylim(0, 1.02)
        _ax.tick_params(labelsize=11)
        _ax.yaxis.set_major_formatter(_FuncFormatter(lambda _y, _p: f"${_y:g}$"))
        if _name == "prevalence":
            _ax.set_xscale("log")
            _ax.set_ylabel(r"$P(I\,|\,{+})$", fontsize=13)
        else:
            _ax.xaxis.set_major_formatter(_FuncFormatter(lambda _x, _p: f"${_x:g}$"))
        for _sp in ("top", "right"):
            _ax.spines[_sp].set_visible(False)
        q1_curve_rows.append((f"{_name} increased to ${_val(_v)}$" + (" (max)" if _base[_name] + _step > 1 else ""), f"$P(I \\mid +) = {_p3(_post(**{_name: _v}))}$"))
    return q1_curve_fig, q1_curve_rows


@app.cell(hide_code=True)
def _(Figure, d_prev, d_sens, d_spec, lk, np, population_grid):
    # Q1(d) figure: 1 test vs 2 independent tests
    _pop, _N = 10000, 50
    _per = _pop / _N**2
    _prev, _sens, _spec = d_prev.value, d_sens.value, d_spec.value
    _ninf = round(_prev * _pop)
    _nnot = _pop - _ninf

    def _p3(v):
        return "1" if v == 1 else f"{v:.3f}"

    def _dec(v):
        return f"{v:.6f}".rstrip("0").rstrip(".") or "0"

    q1_two_fig = Figure(figsize=(lk.FULL, 2 * 4.85), layout="constrained")
    for _ax, _tests in zip(q1_two_fig.subplots(2, 1), (1, 2)):
        _tp = round(_ninf * _sens**_tests)
        _fp = round(_nnot * (1 - _spec) ** _tests)
        _word = "positive" if _tests == 1 else "positive twice"
        _not = "not positive" if _tests == 1 else "not positive on both tests"
        population_grid(_ax, [(_tp, lk.BLUE, f"infected, {_word}"), (_ninf - _tp, lk.ORANGE, f"infected, {_not}"), (_fp, lk.RED, f"not infected, {_word}"), (_nnot - _fp, lk.LIGHT, f"not infected, {_not}")], _per, _N)
        _ax.set_title("1 test" if _tests == 1 else "2 tests", fontsize=13, loc="left")
        _ax.text(0, _N + 1.5, f"{_word}: {_tp:,} infected + {_fp:,} not infected = {_tp + _fp:,}".replace(",", "\u2009"), fontsize=12, va="top")

    _lines = ["| results | $P(\\text{results} \\mid I)$ | $P(\\text{results} \\mid I^c)$ | $P(I \\mid \\text{results})$ |", "|:--|--:|--:|--:|"]
    for _res in ("+", "++"):
        _a = float(np.prod([_sens if c == "+" else 1 - _sens for c in _res]))
        _b = float(np.prod([1 - _spec if c == "+" else _spec for c in _res]))
        _exact = f"${_p3(_prev * _a / (_prev * _a + (1 - _prev) * _b))}$" if _a + _b > 0 else "need possible results"
        _lines.append(rf"| ${', '.join(_res)}$ | ${_dec(_a)}$ | ${_dec(_b)}$ | {_exact} |")
    q1_two_table = "\n".join(_lines)
    _ninf_s = f"{_ninf:,}".replace(",", r"\,")
    q1_two_info = f"Population $10\\,000$, with ${_ninf_s}$ infected; one square $= 4$ people."
    return q1_two_fig, q1_two_info, q1_two_table


@app.cell(hide_code=True)
def _(c_prev, c_sens, c_spec, d_prev, d_sens, d_spec, lk, q1_curve_fig, q1_curve_rows, q1_grid_fig, q1_two_fig, q1_two_info, q1_two_table, t_prev, t_sens, t_spec):
    # module: q1
    # exercise: diagnostic testing
    lk.exercise(
        [
            r"""
            A disease has prevalence $P(I) = 0.01$, and a test for this disease has sensitivity $P(+ \mid I) = 0.80$ and specificity $P(- \mid I^c) = 0.95$, where $I$ is the event that a randomly chosen person is infected and $+$ the event that the test is positive.

            a) Find the probability that a person who tests positive is infected, $P(I \mid +)$.

            b) Find $P(I \mid +)$ when we increase (i) the prevalence to $0.05$; (ii) the sensitivity to $0.84$; (iii) the specificity to $0.99$. Assume the other two values are kept as in (a).
            """,
            lk.interactive(
                q1_grid_fig,
                controls=[t_prev, t_sens, t_spec],
            ),
            lk.interactive(
                q1_curve_fig,
                controls=[c_prev, c_sens, c_spec],
                readout=lk.table(q1_curve_rows),
            ),
            r"""
            c) Find the maximum $P(I \mid +)$ when only the sensitivity can change.

            d) Find $P(I \mid +, +)$ for two tests independent given infection status.
            """,
            lk.interactive(
                [q1_two_info, q1_two_table, q1_two_fig],
                controls=[d_prev, d_sens, d_spec],
            ),
        ],
        label="ex-bayes",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: q1
    # solution: diagnostic testing
    lk.solution(
        r"""
        a) $P(I \mid +) = \dfrac{0.01 \times 0.8}{0.01 \times 0.8 + 0.99 \times 0.05} = \dfrac{0.008}{0.008 + 0.0495} \approx 0.139$: 80 true and 495 false positives among $10\,000$.

        b) (i) $400 / (400 + 475) \approx 0.457$; (ii) $84 / (84 + 495) \approx 0.145$; (iii) $80 / (80 + 99) \approx 0.447$. The sensitivity acts on the 100 infected, the specificity on the $9\,900$ healthy.

        c) At sensitivity 1: $100 / (100 + 495) \approx 0.168$.

        d) $\dfrac{0.01 \times 0.8^2}{0.01 \times 0.8^2 + 0.99 \times 0.05^2} = \dfrac{0.0064}{0.008875} \approx 0.721$.
        """,
        of="ex-bayes",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: q2
    # section
    lk.section("Sampling with and without replacement")
    return


@app.cell(hide_code=True)
def _(Figure, MaxNLocator, binomial_pmf, hypergeometric_pmf, lk, neg_binomial_pmf, neg_hypergeometric_pmf, np, s_seed):
    # Q2(a)-(d) simulation: 10 000 playlist runs for players A and B
    _N, _K, _n, _r = 20, 4, 10, 2
    _m, _total = 10000, 10000
    _p = _K / _N
    _rng = np.random.default_rng(int(s_seed.value))
    _seqB = _rng.random((_total, _N)).argsort(axis=1) < _K
    _seqA = _rng.random((_total, 4 * _N)) < _p
    while np.any(_seqA.sum(axis=1) < _r):
        _seqA = np.concatenate((_seqA, _rng.random((_total, 2 * _N)) < _p), axis=1)

    def _measure(seq):
        X = seq[:, :_n].sum(axis=1)
        return X, (np.cumsum(seq, axis=1) >= _r).argmax(axis=1) + 1

    _XA, _YA = _measure(_seqA)
    _XB, _YB = _measure(_seqB)
    _col = {"A": lk.BLUE, "B": lk.RED}
    _STRIP, _ROWS = max(40, int(np.ceil(1.5 * _n / 10) * 10)), 12

    q2_sfig = Figure(figsize=(lk.FULL, 2 * (0.25 * _ROWS + 0.75)), layout="constrained")
    for _ax, _name, _seq in zip(q2_sfig.subplots(2, 1, sharex=True), ("A", "B"), (_seqA, _seqB)):
        for _row in range(_ROWS):
            _s = _seq[_row][:_STRIP]
            _X = int(_seq[_row][:_n].sum())
            _Y = int(np.flatnonzero(_seq[_row])[_r - 1] + 1)
            _pos = np.arange(1, len(_s) + 1)
            _ax.scatter(_pos[~_s], np.full((~_s).sum(), -_row), s=16, marker="s", facecolors="white", edgecolors=lk.GREY, linewidths=0.5, zorder=2)
            _ax.scatter(_pos[_s], np.full(_s.sum(), -_row), s=16, marker="s", color=_col[_name], linewidths=0.5, zorder=2)
            if _Y <= _STRIP:
                _ax.plot(_Y, -_row, "o", mfc="none", mec=lk.GREEN, ms=8.5, mew=1.4, zorder=3)
            _ax.text(1.012, -_row, f"$X = {_X}$", transform=_ax.get_yaxis_transform(), va="center", fontsize=11)
            _ax.text(1.115, -_row, f"$Y = {_Y}$", transform=_ax.get_yaxis_transform(), va="center", fontsize=11)
        _ax.axvspan(0.5, min(_n, _STRIP) + 0.5, color=lk.LIGHT, lw=0, zorder=0)
        _ax.set_ylabel(f"player {_name}", fontsize=13)
        _ax.set_xlim(0.5, _STRIP + 0.5)
        _ax.set_ylim(-_ROWS + 0.4, 0.6)
        _ax.set_yticks(-np.arange(_ROWS), np.arange(1, _ROWS + 1))
        _ax.tick_params(labelsize=10)
        for _sp in ("top", "right"):
            _ax.spines[_sp].set_visible(False)
    q2_sfig.axes[1].set_xlabel(f"song (first {_STRIP} of each run)", fontsize=13)

    _pmfs = {
        "A": (lambda x: binomial_pmf(x, _n, _p), lambda y: neg_binomial_pmf(y, _r, _p), rf"\mathrm{{B}}({_n}, {_p:.3g})", rf"\mathrm{{NB}}({_r}, {_p:.3g})"),
        "B": (lambda x: hypergeometric_pmf(x, _N, _K, _n), lambda y: neg_hypergeometric_pmf(y, _N, _K, _r), rf"\mathrm{{HG}}({_N}, {_K}, {_n})", rf"\mathrm{{NHG}}({_N}, {_K}, {_r})"),
    }
    _YMAX = int(max(_YA[:_m].max(), _YB[:_m].max()))
    q2_hfig = Figure(figsize=(lk.FULL, 5.0), layout="constrained")
    _hx, _hy = q2_hfig.subplots(2, 1)
    _xs = np.arange(0, _n + 1)
    _ys = np.arange(_r, _YMAX + 1)
    _wide = len(_ys) > 120
    for _k, (_name, _X, _Y) in enumerate((("A", _XA, _YA), ("B", _XB, _YB))):
        _off = (_k - 0.5) * 0.4
        _hx.bar(_xs + _off, np.bincount(_X[:_m], minlength=_n + 1) / _m, width=0.4, color=lk.LIGHT, edgecolor=_col[_name], lw=0.8)
        _freq = np.bincount(_Y[:_m], minlength=_YMAX + 1)[_r:] / _m
        if _wide:
            _hy.stairs(_freq, np.arange(_r - 0.5, _YMAX + 1), color=_col[_name], lw=0.7)
        else:
            _hy.bar(_ys + _off, _freq, width=0.4, color=lk.LIGHT, edgecolor=_col[_name], lw=0.8)
        for _ax, _grid, _f in ((_hx, _xs, _pmfs[_name][0]), (_hy, _ys, _pmfs[_name][1])):
            _vals = [_f(int(v)) for v in _grid]
            if _ax is _hy and _wide:
                _ax.plot(_grid, _vals, "o", color=_col[_name], ms=1.5)
            else:
                _ax.vlines(_grid + _off, 0, _vals, color=_col[_name], lw=0.9)
                _ax.plot(_grid + _off, _vals, "o", color=_col[_name], ms=3.5 if len(_grid) < 40 else 2.5)
        _hx.text(0.84 + 0.16 * _k, 1.03, f"player {_name}", color=_col[_name], fontsize=12, ha="right", va="bottom", transform=_hx.transAxes)
    _hx.set_xlabel("$X$", fontsize=13)
    _hy.set_xlabel("$Y$", fontsize=13)
    _hx.set_xlim(-0.6, _n + 0.6)
    _hy.set_xlim(_r - 0.6, max(_YMAX, _r + 4) + 0.6)
    for _ax in (_hx, _hy):
        _ax.set_ylabel("fraction of runs", fontsize=13)
        _ax.tick_params(labelsize=11)
        _ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        for _sp in ("top", "right"):
            _ax.spines[_sp].set_visible(False)

    _exact = {"A": (_n * _p, _n * _p * (1 - _p), _r / _p), "B": (_n * _p, _n * _p * (1 - _p) * (_N - _n) / (_N - 1), _r * (_N + 1) / (_K + 1))}
    _lo_x = max(0, int(np.floor(_n * _p - 1.5 * np.sqrt(_n * _p * (1 - _p)))))
    _hi_x = int(np.ceil(_n * _p + 1.5 * np.sqrt(_n * _p * (1 - _p))))
    _tail_y = int(round((_r / _p + np.sqrt(_r * (1 - _p)) / _p) / 5) * 5)
    _labels = [
        "distribution of $X$",
        "distribution of $Y$",
        "mean of $X$",
        "variance of $X$",
        "mean of $Y$",
        "$P(X = 0)$" if _lo_x == 0 else rf"$P(X \leq {_lo_x})$",
        rf"$P(X \geq {_hi_x})$",
        rf"$P(X \geq {_r})$",
        rf"$P(Y \leq {_n})$",
        rf"$P(Y > {_tail_y})$",
    ]
    _columns = []
    for _name, _X, _Y in (("A", _XA, _YA), ("B", _XB, _YB)):
        _EX, _VX, _EY = _exact[_name]
        _Xm, _Ym = _X[:_m], _Y[:_m]
        _fx, _fy = _pmfs[_name][0], _pmfs[_name][1]
        _sim = [(_Xm <= _lo_x).mean(), (_Xm >= _hi_x).mean(), (_Xm >= _r).mean(), (_Ym <= _n).mean(), (_Ym > _tail_y).mean()]
        _exa = [sum(_fx(x) for x in range(0, _lo_x + 1)), sum(_fx(x) for x in range(_hi_x, _n + 1)), sum(_fx(x) for x in range(_r, _n + 1)), sum(_fy(y) for y in range(_r, _n + 1)), 1 - sum(_fy(y) for y in range(_r, _tail_y + 1))]
        _columns.append(["", ""] + [f"${v:.2f}$" for v in (_Xm.mean(), _Xm.var(), _Ym.mean())] + [f"${abs(v):.3f}$" for v in _sim])
        _columns.append([f"${_pmfs[_name][2]}$", f"${_pmfs[_name][3]}$"] + ["$" + f"{v:.3f}".rstrip("0").rstrip(".") + "$" for v in (_EX, _VX, _EY)] + [f"${abs(round(v, 3)):.3f}$" for v in _exa])
    _mtxt = f"{_m:,}".replace(",", r"\,")
    _lines = [f"| first ${_mtxt}$ runs | player A, sim | player A, exact | player B, sim | player B, exact |", "|:--|--:|--:|--:|--:|"]
    _lines += [f"| {_label} | " + " | ".join(c[i] for c in _columns) + " |" for i, _label in enumerate(_labels)]
    q2_table = "\n".join(_lines)

    _seq = _seqB[0][:_n]
    _before = np.r_[0, np.cumsum(_seq)[:-1]]
    _nlines = ["| player B, run 1: song | by the artist? | $P$(artist), given earlier songs, player B | $P$(artist), player A |", "|--:|:-:|--:|--:|"]
    for _j in range(_n):
        _nlines.append(f"| {_j + 1} | " + (r"$\bullet$" if _seq[_j] else r"$\cdot$") + f" | ${_K - int(_before[_j])}/{_N - _j}$ | ${_p:.3g}$ |")
    q2_run1 = "\n".join(_nlines)
    q2_hist_note = "Bars show the fraction of $10\\,000$ runs and stems the exact pmf." + (" For $Y$, bars appear as an outline and the exact pmf as dots." if _wide else "")
    return q2_hfig, q2_hist_note, q2_run1, q2_sfig, q2_table


@app.cell(hide_code=True)
def _(Figure, MaxNLocator, binomial_pmf, hypergeometric_pmf, lk, np, z_seed, z_sizes):
    # Q2(e) simulation: binomial vs hypergeometric as N grows
    _n, _p, _reps = 10, 0.2, 10000
    _tokens = list(dict.fromkeys(v.strip() for v in z_sizes.value.replace(";", ",").split(",") if v.strip()))
    _sizes = [int(v) for v in _tokens if v.isdigit() and int(v) >= _n and round(int(v) * _p) >= 1]
    _rows = ["| $N$ | $K$ | $\\mathrm{Var}(X)$: player A, sim | player A, exact | player B, sim | player B, exact |", "|--:|--:|--:|--:|--:|--:|"]
    q2_nfig = None
    if _sizes:
        _rng = np.random.default_rng(int(z_seed.value))
        _counts = {N: (_rng.binomial(_n, round(N * _p) / N, size=_reps), _rng.hypergeometric(round(N * _p), N - round(N * _p), _n, size=_reps)) for N in _sizes}
        _ncols = min(len(_sizes), 4)
        _nrows = -(-len(_sizes) // _ncols)
        q2_nfig = Figure(figsize=(lk.FULL, 2.9 * _nrows), layout="constrained")
        q2_nfig.get_layout_engine().set(wspace=0.06)
        _axes = np.atleast_1d(q2_nfig.subplots(_nrows, _ncols, sharey=True, squeeze=False)).ravel()
        _xs = np.arange(0, _n + 1)
        for _ax in _axes[len(_sizes) :]:
            _ax.axis("off")
        for _i, (_ax, _Nn) in enumerate(zip(_axes, _sizes)):
            _Kk = round(_Nn * _p)
            for _k, (_vals, _pmf, _colour) in enumerate(((_counts[_Nn][0], lambda x, N=_Nn, K=_Kk: binomial_pmf(x, _n, K / N), lk.BLUE), (_counts[_Nn][1], lambda x, N=_Nn, K=_Kk: hypergeometric_pmf(x, N, K, _n), lk.RED))):
                _off = (_k - 0.5) * 0.4
                _exact = [_pmf(int(x)) for x in _xs]
                _ax.bar(_xs + _off, np.bincount(_vals, minlength=_n + 1) / _reps, width=0.4, color=lk.LIGHT, edgecolor=_colour, lw=0.7)
                _ax.vlines(_xs + _off, 0, _exact, color=_colour, lw=0.9)
                _ax.plot(_xs + _off, _exact, "o", color=_colour, ms=3)
            _ax.set_xlabel(f"$X$,  $N = {_Nn}$", fontsize=13)
            _ax.set_xlim(-0.6, _n + 0.6)
            _ax.tick_params(labelsize=11)
            _ax.xaxis.set_major_locator(MaxNLocator(integer=True))
            for _sp in ("top", "right"):
                _ax.spines[_sp].set_visible(False)
            if _i % _ncols == 0:
                _ax.set_ylabel("fraction of runs", fontsize=13)
        _axes[_ncols - 1].text(1.0, 1.03, "player B", color=lk.RED, fontsize=12, ha="right", va="bottom", transform=_axes[_ncols - 1].transAxes)
        _axes[_ncols - 1].annotate("player A", (1.0, 1.03), xycoords="axes fraction", xytext=(-64, 0), textcoords="offset points", color=lk.BLUE, fontsize=12, ha="right", va="bottom")
    for _v in _tokens:
        if not _v.isdigit():
            _rows.append(f"| {_v} | | need a whole number | | | |")
        elif int(_v) not in _sizes:
            _rows.append(f"| ${int(_v)}$ | ${round(int(_v) * _p)}$ | need $N \\geq 10$ | | | |")
        else:
            _Nn, _Kk = int(_v), round(int(_v) * _p)
            _q = _Kk / _Nn
            _ex = [f"{v:.3f}".rstrip("0").rstrip(".") for v in (_n * _q * (1 - _q), _n * _q * (1 - _q) * (_Nn - _n) / max(_Nn - 1, 1))]
            _rows.append(f"| ${_Nn}$ | ${_Kk}$ | ${_counts[_Nn][0].var():.2f}$ | ${_ex[0]}$ | ${_counts[_Nn][1].var():.2f}$ | ${_ex[1]}$ |")
    if not _tokens:
        _rows.append("| need playlist sizes $N \\geq 10$, separated by commas | | | | | |")
    q2_ntable = "\n".join(_rows)
    return q2_nfig, q2_ntable


@app.cell(hide_code=True)
def _(lk, q2_hfig, q2_hist_note, q2_nfig, q2_ntable, q2_run1, q2_sfig, q2_table, s_seed, z_seed, z_sizes):
    # module: q2
    # exercise: playlist sampling
    _n_parts = [q2_ntable] + (["Bars show the fraction of $10\\,000$ runs and stems the exact pmf.", q2_nfig] if q2_nfig is not None else [])
    lk.exercise(
        [
            r"""
            A playlist contains $N = 20$ songs, $K = 4$ by one artist. Player A selects each song independently at random from the whole playlist; songs can repeat. Player B plays the songs in a random order; each song only once. Let $X$ count the number of songs by the artist among the first 10 songs played, and $Y$ the number of songs played up to and including the second song by the artist. Answer for both players.

            a) Calculate $E[X]$, $\mathrm{Var}(X)$ and $E[Y]$.

            b) Find $P(X \geq 2)$ and $P(Y \leq 10)$.

            c) Identify the runs with $X \geq 2$ and those with $Y \leq 10$.

            d) Compare $P(X = 0)$, $P(X \geq 4)$ and $P(Y > 15)$. Explain in one sentence.
            """,
            lk.interactive(
                [
                    q2_table,
                    r"The first 12 runs of each player. Filled square: a song by the artist; shaded: the songs counted in $X$; ring: the song counted by $Y$.",
                    q2_sfig,
                    q2_hist_note,
                    q2_hfig,
                    q2_run1,
                ],
                controls=[s_seed],
            ),
            r"""
            e) Compare the distributions of $X$ for $N = 20$, $40$, $200$, $2000$, with $K/N = 0.2$.
            """,
            lk.interactive(
                _n_parts,
                controls=[z_sizes, z_seed],
            ),
        ],
        label="ex-playlist",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: q2
    # solution: playlist sampling
    lk.solution(
        r"""
        a) Player A: ${X \sim \mathrm{B}(10, 0.2)}$, $E[X] = 2$, $\mathrm{Var}(X) = 1.6$; ${Y \sim \mathrm{NB}(2, 0.2)}$, $E[Y] = 10$. Player B: ${X \sim \mathrm{HG}(20, 4, 10)}$, $E[X] = 2$, $\mathrm{Var}(X) = 1.6 \cdot 10/19 \approx 0.842$; ${Y \sim \mathrm{NHG}(20, 4, 2)}$, $E[Y] = 2 \cdot 21/5 = 8.4$.

        b) Player A: $P(X \geq 2) = 1 - 0.8^{10} - 10 (0.2) 0.8^9 \approx 0.624$ and $P(Y \leq 10) = \sum_{y=2}^{10} (y - 1)(0.2)^2 (0.8)^{y-2} \approx 0.624$. Player B: $P(X \geq 2) = 1 - \left[\dbinom{16}{10} + 4 \dbinom{16}{9}\right] / \dbinom{20}{10} \approx 0.709$ and $P(Y \leq 10) \approx 0.709$. The same event: the second song by the artist plays by song 10 exactly when at least two of the first ten are by the artist.

        c) The same runs, for the same reason.

        d) Player A in all three:

        > $P(X = 0)$ is $0.107$ against $0.043$,

        > $P(X \geq 4)$ is $0.121$ against $0.043$,

        > and $P(Y > 15) = 0.8^{15} + 15 (0.2) 0.8^{14} \approx 0.167$ against $\left[\dbinom{16}{15} + 4 \dbinom{16}{14}\right] / \dbinom{20}{15} \approx 0.032$, at most one song by the artist among the first 15: one run in six against one in thirty.

        Under player B each song by the artist lowers the chance of the next one $(4/20 \to 3/19)$ and each other song raises it $(4/20 \to 4/19)$; under player A it is $0.2$ always.

        e) $\mathrm{Var}(X)$ under player B: $0.842$, $1.231$, $1.528$, $1.593$, against $1.6$. By $2\,000$ songs, selecting ten songs hardly changes the artist's share of the remaining playlist, so the two distributions become nearly equal.
        """,
        of="ex-playlist",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: q3
    # section
    lk.section("Poisson arrivals and waiting times")
    return


@app.cell(hide_code=True)
def _(Figure, a_cut, a_seed, lk, np, seat_open_probability):
    # Q3 simulation: millisecond slots for a Poisson process at rate 2/s
    _rate, _seats, _tcut = 2.0, 60, float(a_cut.value)
    _runs = 10000
    _span = max(_tcut, 1.5 * _seats / _rate)
    _rng = np.random.default_rng(int(a_seed.value))
    _slots = 1000
    _cols = max(_seats, int(_rate * _span + 4 * np.sqrt(_rate * _span) + 20))
    _arr = _rng.geometric(_rate / _slots, size=(_runs, _cols)).cumsum(axis=1)
    while np.any(_arr[:, -1] <= _span * _slots):
        _arr = np.concatenate((_arr, _arr[:, -1, None] + _rng.geometric(_rate / _slots, size=(_runs, 32)).cumsum(axis=1)), axis=1)
    _T = _arr[:, _seats - 1] / _slots
    _TMAX = float(np.ceil(max(_tcut * 1.1, _T.max()) / 5) * 5)
    _Rcut = (_arr <= round(_tcut * _slots)).sum(axis=1)
    _open = _Rcut < _seats

    _show = _arr[:15]
    while np.any(_show[:, -1] <= _TMAX * _slots):
        _show = np.concatenate((_show, _show[:, -1, None] + _rng.geometric(_rate / _slots, size=(15, 64)).cumsum(axis=1)), axis=1)
    q3_tfig = Figure(figsize=(lk.FULL, 4.2), layout="constrained")
    _ax = q3_tfig.subplots()
    for _row in range(15):
        _c = lk.BLUE if _open[_row] else lk.GREY
        _vis = _show[_row] / _slots
        _vis = _vis[_vis <= _TMAX]
        _ax.hlines(-_row, 0, _TMAX, color=lk.LIGHT, lw=1, zorder=1)
        _ax.scatter(_vis, np.full(len(_vis), -_row), color=_c, s=5, zorder=2)
        _ax.plot(_T[_row], -_row, "|", color=lk.GREEN, ms=13, mew=2, zorder=3)
        _ax.text(1.012, -_row, f"$R(t) = {_Rcut[_row]}$", transform=_ax.get_yaxis_transform(), va="center", fontsize=11)
    _ax.axvline(_tcut, color=lk.GREY, ls=(0, (4, 3)), lw=1, zorder=1)
    _ax.text(_tcut, 1.02, f"$t = {_tcut:g}$", ha="center", va="bottom", fontsize=12, transform=_ax.get_xaxis_transform())
    _ax.set_yticks(-np.arange(15), np.arange(1, 16))
    _ax.set_xlabel("seconds after opening", fontsize=13)
    _ax.set_ylabel("opening", fontsize=13)
    _ax.set_xlim(0, _TMAX)
    _ax.set_ylim(-14.7, 0.7)
    _ax.tick_params(labelsize=11)
    for _sp in ("top", "right"):
        _ax.spines[_sp].set_visible(False)

    q3_hfig = Figure(figsize=(lk.FULL, 5.0), layout="constrained")
    _h, _o = q3_hfig.subplots(2, 1, sharex=True)
    _bins = np.linspace(0, _TMAX, 61)
    _h.hist(_T, bins=_bins, weights=np.full(len(_T), 1 / len(_T)), color=lk.LIGHT, edgecolor=lk.BLUE, lw=0.7)
    _h.axvline(_T.mean(), color=lk.GREEN, lw=1.4)
    _h.text(_T.mean(), 1.02, "mean", color=lk.GREEN, ha="center", va="bottom", fontsize=12, transform=_h.get_xaxis_transform())
    _h.set_ylabel("fraction of openings", fontsize=13)
    _grid = np.linspace(0, _TMAX, 300)
    _o.plot(_grid, [seat_open_probability(t, _seats, _rate) for t in _grid], color=lk.BLUE, lw=1.4)
    _dots = np.linspace(0, _TMAX, 41)
    _o.plot(_dots, [(_T > t).mean() for t in _dots], "o", color="black", ms=3)
    _o.axvline(_tcut, color=lk.GREY, ls=(0, (4, 3)), lw=1)
    _o.text(_tcut, 1.02, f"$t = {_tcut:g}$", ha="center", va="bottom", fontsize=12, transform=_o.get_xaxis_transform())
    _o.set_xlabel("seconds after opening", fontsize=13)
    _o.set_ylabel("seat still open", fontsize=13)
    _o.set_xlim(0, _TMAX)
    _o.set_ylim(0, 1.04)
    for _ax in (_h, _o):
        _ax.tick_params(labelsize=11)
        for _sp in ("top", "right"):
            _ax.spines[_sp].set_visible(False)

    def _ex(v):
        return f"{v:.2f}".rstrip("0").rstrip(".")

    _rows = [
        f"| ${_runs:,}$ simulated openings | simulated | exact |".replace(",", r"\,"),
        "|:--|--:|--:|",
        f"| mean of $T({_seats})$ | ${_T.mean():.2f}$ | ${_ex(_seats / _rate)}$ |",
        f"| standard deviation of $T({_seats})$ | ${_T.std():.2f}$ | ${_ex(np.sqrt(_seats) / _rate)}$ |",
    ] + [f"| seat open at $t = {t:g}$ | ${(_T > t).mean():.3f}$ | ${seat_open_probability(t, _seats, _rate):.3f}$ |" for t in (20.0, 30.0, 40.0)]
    q3_table = "\n".join(_rows)
    return q3_hfig, q3_table, q3_tfig


@app.cell(hide_code=True)
def _(a_cut, a_seed, lk, q3_hfig, q3_table, q3_tfig):
    # module: q3
    # exercise: course registration
    lk.exercise(
        [
            r"""
            A course has 60 seats. After registration opens, requests arrive following a Poisson model at rate 2 per second. Let $R(t)$ be the number of requests in the first $t$ seconds and $T(r)$ be the time of the $r$-th request. The course fills at $T(60)$.

            a) Find $P(R(1) = 0)$, $E[T(1)]$ and $E[T(60)]$.

            b) Express “a seat is still open at time $t$” using $R(t)$, and using $T(60)$.

            c) Find the mean and standard deviation of $T(60)$ from $10\,000$ simulated openings. Compare with (a).

            d) Find the probability that a seat is still open at 20, 30 and 40 seconds.
            """,
            lk.interactive(
                [
                    q3_table,
                    r"The first 15 openings. Dots: requests (grey rows: the course is full by the cutoff $t$); bar: request $60$, at time $T(60)$.",
                    q3_tfig,
                    r"Above: the simulated values of $T(60)$. Below, curve: $P(R(t) < 60)$; dots: the fraction of openings with $T(60) > t$.",
                    q3_hfig,
                ],
                controls=[a_cut, a_seed],
            ),
        ],
        label="ex-poisson",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: q3
    # solution: course registration
    lk.solution(
        r"""
        a) $R(1) \sim \mathrm{Pois}(2)$: $P(R(1) = 0) = e^{-2} \approx 0.135$. One request per half second on average: $E[T(1)] = 1/2$ s and $E[T(60)] = 60/2 = 30$ s.

        b) $\{R(t) < 60\} = \{T(60) > t\}$: fewer than 60 requests by time $t$ exactly when the 60th request comes after $t$.

        c) Simulated mean $\approx 30$ s; standard deviation $\approx 3.9$ s ($T(60) \sim \mathrm{Gamma}(60, 2)$, variance $60/4$).

        d) $P(R(t) < 60)$ with $R(t) \sim \mathrm{Pois}(2t)$: $0.998$ at $t = 20$, $0.483$ at $t = 30$, $0.009$ at $t = 40$.
        """,
        of="ex-poisson",
    )
    return


if __name__ == "__main__":
    app.run()
