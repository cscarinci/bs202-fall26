import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 7 · Hypergeometric and negative hypergeometric models", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import math
    import sys

    import marimo as mo
    import numpy as np
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, math, mo, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(7, "Hypergeometric and negative hypergeometric models")
    return


@app.cell(hide_code=True)
def _(Figure, lk):
    # Helpers of this lecture: pmf plots with thin stems

    def pmf_axes(xlabel, h=2.8):
        """A full-width figure with one axis for pmf plots: integer ticks, no top/right spines."""
        from matplotlib.ticker import FuncFormatter, MaxNLocator

        fig = Figure(figsize=(5.6, h), layout="constrained")
        ax = fig.subplots()
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:g}$"))
        ax.set_xlabel(xlabel)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        return fig, ax

    def stems(ax, xs, ps, color, dx=0.0, dots=None):
        """A pmf as thin vertical stems with a dot, shifted sideways by `dx` to sit next to a second pmf;
        on a long range (more than 60 values) the stems would merge, so only the dots are drawn."""
        if (len(xs) > 60) if dots is None else dots:
            ax.plot(xs, ps, "o", color=color, ms=2.2)
        else:
            pos = [x + dx for x in xs]
            ax.vlines(pos, 0, ps, color=color, lw=1.0)
            ax.plot(pos, ps, "o", color=color, ms=3.5)

    return pmf_axes, stems


@app.cell(hide_code=True)
def _(lk):
    # Controls of the interactive figures. They are shown inside their figures, so modules can be moved freely.
    hN = lk.slider(10, 1000, step=10, value=1000, label="$N$")
    hK = lk.slider(1, 200, step=1, value=50, label="$K$")
    hn = lk.slider(1, 200, step=1, value=100, label="$n$")
    gN = lk.slider(2, 200, step=1, value=30, label="$N$")
    gK = lk.slider(1, 60, step=1, value=10, label="$K$")
    gr = lk.slider(1, 20, step=1, value=3, label="$r$")
    return gK, gN, gr, hK, hN, hn


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap: binomial and negative binomial models
    lk.recap(
        r"**Binomial models**: count number of “successes” in a fixed number $n$ of independent trials ($P(\{H\}) = p$, $P(\{T\}) = 1 - p = q$):",
        r"> $S = \{ c_1 c_2 \cdots c_n \mid c_i = H \text{ or } T \}$, &nbsp; $P(c_1 c_2 \cdots c_n) = p^x q^{n-x}$ if $X = \#(H) = x$",
        r"> $\Longrightarrow$ &nbsp; $f_X(x) = \mathrm{Binom}(n, p)(x) = \dbinom{n}{x} p^x q^{n-x}$ for $x \in S_X = \{0, 1, \dots, n\}$ ($0$ otherwise)",
        lk.gap(),
        r"**Negative binomial models**: count number of trials until a fixed target $r$ of successes is achieved:",
        r"> $S = \{ c_1 \cdots c_{n-1} c_n \mid n \geq r,\ c_n = H,\ \#(H \text{ in } c_1 \cdots c_{n-1}) = r - 1 \}$, &nbsp; $P(c_1 \cdots c_n) = p^r q^{n-r}$",
        r"> $\Longrightarrow$ &nbsp; $f_Y(y) = \mathrm{NBinom}(r, p)(y) = \dbinom{y - 1}{r - 1} p^r q^{y-r}$ for $y \in S_Y = \{r, r + 1, \dots\}$ ($0$ otherwise)",
        title="Last time",
        topic="Binomial and negative binomial models",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 3.7")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # section
    lk.section("Hypergeometric models")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # definition: hypergeometric model
    lk.definition(
        r"""
        A **hypergeometric model** is an experiment that

        > 1\. &nbsp; consists of a sequence of trials

        > 2\. &nbsp; each single trial has one of two outcomes, with exactly $K$ possible “successes” and $N - K$ possible “failures” in total, and all combinations of the $K$ possible successes among the $N$ possible trials are equally likely

        > 3\. &nbsp; measures the number $X$ of “successes” in a fixed number $n$ of trials
        """,
        label="def-hg-model",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # remark: trials are not independent
    lk.remark(r"The trials are **not independent**!")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # illustration: coins from a bag, the sample space, the probabilities of outcomes, two checks and the pmf
    lk.prose(
        r"""
        $\leadsto$ &nbsp; draw coins from a bag with $K$ red and $N - K$ blue coins, without replacing them

        > count $X = \#(\text{red coins in } n \text{ draws})$

        > $S = \{ c_1 c_2 \cdots c_n \mid c_i \in \{R, B\},\ \#(R) \leq K,\ \#(B) \leq N - K \}$

        > $S_X = \{0, 1, \dots, n\}$ when $n \leq K$ and $n \leq N - K$

        $$
        P(\{c_1 c_2 \cdots c_n\}) = \frac{\dbinom{N - n}{K - x}}{\dbinom{N}{K}}, \quad \text{if } X(c_1 c_2 \cdots c_n) = x.
        $$

        > $\leadsto$ &nbsp; $N = 5$, $K = 3$, $n = 3$

        $$
        \begin{aligned}
        P(\{RBB\}) &= \frac{3}{5} \cdot \frac{2}{4} \cdot \frac{1}{3} = \frac{\dbinom{5 - 3}{3 - 1}}{\dbinom{5}{3}} = \frac{1}{\dfrac{5!}{2! \, 3!}},\\[12pt]
        P(\{BRR\}) &= \frac{2}{5} \cdot \frac{3}{4} \cdot \frac{2}{3} = \frac{\dbinom{5 - 3}{3 - 2}}{\dbinom{5}{3}} = \frac{2!}{\dfrac{5!}{2! \, 3!}}.
        \end{aligned}
        $$

        > $\leadsto$ &nbsp; $N = 9$, $K = 5$, $n = 4$

        $$
        P(\{BBBR\}) = \frac{\dbinom{5}{4}}{\dbinom{9}{5}} = \frac{4}{9} \cdot \frac{3}{8} \cdot \frac{2}{7} \cdot \frac{5}{6}.
        $$
        """,
        r"""
        $$
        \begin{aligned}
        f_X(x) &= \frac{\dbinom{N - n}{K - x}}{\dbinom{N}{K}} \times \underbrace{\#(\text{outcomes with } x \ R\text{s})}_{\binom{n}{x}}\\[8pt]
        &= \frac{\dbinom{n}{x} \dbinom{N - n}{K - x}}{\dbinom{N}{K}} = \frac{\dbinom{K}{x} \dbinom{N - K}{n - x}}{\dbinom{N}{n}}.
        \end{aligned}
        $$
        """,
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # definition: hypergeometric distribution
    lk.definition(
        [
            r"A random variable $X$ has a **hypergeometric distribution**, written $X \sim \mathrm{HG}(N, K, n)$, if its pmf is",
            r"$$ f_X(x) = \frac{\dbinom{K}{x} \dbinom{N - K}{n - x}}{\dbinom{N}{n}}, \quad \text{for } x \in \mathbb{Z}, \ 0 \leq x \leq K \text{ and } 0 \leq n - x \leq N - K, $$",
            r"and $f_X(x) = 0$ otherwise.",
        ],
        label="def-hg",
    )
    return



@app.cell(hide_code=True)
def _(lk):
    # module: hypergeometric
    # example: defective devices
    lk.example(
        [
            r"""
            A factory produced 1000 devices, 50 defective

            > we check a sample of 100 distinct devices

            > Probability of 7 defective objects in the sample?

            $X = \#(\text{defective objects in a sample of } 100)$

            > $\leadsto$ &nbsp; $\mathrm{HG}(1000, 50, 100)(x) = \dfrac{\dbinom{50}{x} \dbinom{1000 - 50}{100 - x}}{\dbinom{1000}{100}} = f_X(x)$
            """,
            lk.rows(
                [
                    (r"$\leadsto$", r"$f_X(7) \approx 11\%$"),
                    ("", r"$f_X(5) \approx 19\%$"),
                    ("", r"$f_X(3) \approx 14\%$"),
                ],
                indent=1,
            ),
        ],
        label="ex-devices",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # section
    lk.section("Negative hypergeometric models")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # definition: negative hypergeometric model
    lk.definition(
        r"""
        A **negative hypergeometric model** is an experiment that

        > 1\. &nbsp; consists of a sequence of trials

        > 2\. &nbsp; each single trial has one of two outcomes, with exactly $K$ possible “successes” and $N - K$ possible “failures” in total, and all combinations of the $K$ possible successes among the $N$ possible trials are equally likely

        > 3\. &nbsp; measures the number $Y$ of trials until a fixed number $r$ of “successes”
        """,
        label="def-nhg-model",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # definition: negative hypergeometric distribution
    lk.definition(
        [
            r"A random variable $Y$ has a **negative hypergeometric distribution**, written $Y \sim \mathrm{NHG}(N, K, r)$, if its pmf is",
            r"$$ f_Y(y) = \frac{\dbinom{y - 1}{r - 1} \dbinom{N - y}{K - r}}{\dbinom{N}{K}}, \quad \text{for } y \in \{r, r + 1, \dots, N - K + r\} \quad (r \leq K), $$",
            r"and $f_Y(y) = 0$ otherwise.",
        ],
        label="def-nhg",
    )
    return



@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # remark: equivalent form of the NHG pmf
    lk.remark(
        r"""
        Equivalently,

        $$
        \mathrm{NHG}(N, K, r)(y) = \frac{K}{N} \, \frac{\dbinom{K - 1}{r - 1} \dbinom{N - K}{y - r}}{\dbinom{N - 1}{y - 1}}.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # remark: the four models
    lk.remark(
        [
            r"""
            $$
            \begin{array}{ccc}
            \text{Binomial} & \longleftrightarrow & \text{Hypergeometric}\\[6pt]
            \big\updownarrow & & \big\updownarrow\\[6pt]
            \text{Negative binomial} & \longleftrightarrow & \text{Negative hypergeometric}
            \end{array}
            $$
            """,
            r"> $\longleftrightarrow$ : replacement allowed vs not allowed,",
            r"> $\updownarrow$ : $\#$ successes in $n$ trials vs $\#$ trials until $r$ successes.",
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # theorem: mean and variance
    lk.proposition(
        r"""
        For $X \sim \mathrm{HG}(N, K, n)$ and $Y \sim \mathrm{NHG}(N, K, r)$, with $p = K / N$:

        $$
        E[X] = n \, \frac{K}{N} = np,
        $$

        $$
        \begin{aligned}
        \mathrm{Var}(X) &= n \, \frac{K}{N} \left( 1 - \frac{K}{N} \right) \frac{N - n}{N - 1}\\[6pt]
        &= np(1 - p) \cdot \underbrace{\frac{N - n}{N - 1}}_{\substack{\text{finite population}\\\text{correction term}}},
        \end{aligned}
        $$

        $$
        E[Y] = r \, \frac{N + 1}{K + 1}, \qquad \mathrm{Var}(Y) = \frac{r (N + 1)(N - K)(K + 1 - r)}{(K + 1)^2 (K + 2)}.
        $$
        """,
        label="thm-hg-moments",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: negative hypergeometric
    # proof sketch
    lk.sketch(
        r"""
        Similar trick as for the binomial distribution:

        $$
        x \binom{K}{x} = K \binom{K - 1}{x - 1}, \qquad y \binom{y - 1}{r - 1} = r \binom{y}{r},
        $$

        together with the binomial coefficient identity

        $$
        \binom{N}{n} = \sum_{\substack{0 \leq x \leq K \\ 0 \leq n - x \leq N - K}} \binom{K}{x} \binom{N - K}{n - x}.
        $$

        > $\leadsto$ &nbsp; $(1 + t)^N = (1 + t)^K (1 + t)^{N-K}$ &nbsp; ($x + \ell = n$):

        $$
        \begin{aligned}
        \sum_n \binom{N}{n} t^{N-n} &= \sum_x \binom{K}{x} t^{K-x} \cdot \sum_\ell \binom{N - K}{\ell} t^{N-K-\ell}\\[4pt]
        &= \sum_x \sum_\ell \binom{K}{x} \binom{N - K}{\ell} t^{N - x - \ell} = \sum_n \sum_x \binom{K}{x} \binom{N - K}{n - x} t^{N-n}.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(gK, gN, gr, hK, hN, hn, lk, math, pmf_axes, stems):
    # module: negative hypergeometric
    # illustration: HG(N, K, n) against Binom(n, K/N) and NHG(N, K, r) against NBinom(r, K/N), each with its mean
    def _hg_figure():
        _N, _K, _n = hN.value, hK.value, hn.value
        _fig, _ax = pmf_axes("$x$")
        _ax.text(0, 1.03, r"$\mathrm{HG}(N, K, n)$", color=lk.BLUE, fontsize=12, ha="left", va="bottom", transform=_ax.transAxes)
        _ax.text(1, 1.03, r"$\mathrm{Binom}(n, p)$,  $p = K/N$", color=lk.RED, fontsize=12, ha="right", va="bottom", transform=_ax.transAxes)
        if not (0 <= _K <= _N and 0 <= _n <= _N):
            _ax.axis("off")
            _ax.text(0.5, 0.5, r"need $K \leq N$ and $n \leq N$", fontsize=12, ha="center", va="center", transform=_ax.transAxes)
            return _fig
        _p = _K / _N
        _lo, _hi = max(0, _n - (_N - _K)), min(_K, _n)
        _total = math.comb(_N, _n)
        _xs = list(range(_n + 1))
        _hg = [math.comb(_K, _i) * math.comb(_N - _K, _n - _i) / _total if _lo <= _i <= _hi else 0.0 for _i in _xs]
        _bi = [math.comb(_n, _i) * _p**_i * (1 - _p) ** (_n - _i) for _i in _xs]
        _keep = [_i for _i in _xs if _hg[_i] > 5e-4 or _bi[_i] > 5e-4] or [_lo]
        _a, _b = _keep[0], _keep[-1]
        _mean = _n * _p
        _top = max(max(_hg), max(_bi))
        # HG is drawn only on S_X: no zero dots along the axis
        _on = [_i for _i in range(_a, _b + 1) if _lo <= _i <= _hi]
        _dots = _b - _a + 1 > 60
        stems(_ax, _on, [_hg[_i] for _i in _on], lk.BLUE, -0.15, _dots)
        stems(_ax, _xs[_a : _b + 1], _bi[_a : _b + 1], lk.RED, 0.15, _dots)
        _ax.set_xlim(min(_a, _mean) - 1, max(_b, _mean) + 1)
        _ax.set_ylim(0, 1.3 * _top)
        _ax.plot([_mean, _mean], [0, 1.06 * _top], color=lk.GREEN, lw=1.0, ls=(0, (4, 3)))
        _ax.text(_mean, 1.12 * _top, "$nK/N = np$", color=lk.GREEN, fontsize=12, ha="center", va="bottom")
        return _fig

    def _nhg_figure():
        _N, _K, _r = gN.value, gK.value, gr.value
        _fig, _ax = pmf_axes("$y$")
        _ax.text(0, 1.03, r"$\mathrm{NHG}(N, K, r)$", color=lk.BLUE, fontsize=12, ha="left", va="bottom", transform=_ax.transAxes)
        _ax.text(1, 1.03, r"$\mathrm{NBinom}(r, p)$,  $p = K/N$", color=lk.RED, fontsize=12, ha="right", va="bottom", transform=_ax.transAxes)
        if not (1 <= _r <= _K <= _N):
            _ax.axis("off")
            _ax.text(0.5, 0.5, r"need $1 \leq r \leq K \leq N$", fontsize=12, ha="center", va="center", transform=_ax.transAxes)
            return _fig
        _p = _K / _N
        _total = math.comb(_N, _K)
        _last = _N - _K + _r

        def _nb(y):
            return math.comb(y - 1, _r - 1) * _p**_r * (1 - _p) ** (y - _r)

        # NHG lives on r, ..., N - K + r; NBinom has no upper end: continue until it is negligible
        _ys = list(range(_r, _last + 1))
        while _nb(_ys[-1] + 1) > 5e-4 or _ys[-1] + 1 < _r / _p:
            _ys.append(_ys[-1] + 1)
        _nhg = [math.comb(_y - 1, _r - 1) * math.comb(_N - _y, _K - _r) / _total if _y <= _last else 0.0 for _y in _ys]
        _nbs = [_nb(_y) for _y in _ys]
        _keep = [_i for _i in range(len(_ys)) if _nhg[_i] > 5e-4 or _nbs[_i] > 5e-4] or list(range(len(_ys)))
        _a, _b = _keep[0], _keep[-1]
        _mean_nhg = _r * (_N + 1) / (_K + 1)
        _mean_nb = _r / _p
        _top = max(max(_nhg), max(_nbs))
        _on = [_i for _i in range(_a, _b + 1) if _ys[_i] <= _last]
        _dots = _b - _a + 1 > 60
        stems(_ax, [_ys[_i] for _i in _on], [_nhg[_i] for _i in _on], lk.BLUE, -0.15, _dots)
        stems(_ax, _ys[_a : _b + 1], _nbs[_a : _b + 1], lk.RED, 0.15, _dots)
        _ax.set_xlim(min(_ys[_a], _mean_nhg) - 1, max(_ys[_b], _mean_nb) + 1)
        _ax.set_ylim(0, 1.32 * _top)
        if _K == _N:
            _ax.plot([_mean_nhg, _mean_nhg], [0, 1.06 * _top], color=lk.GREEN, lw=1.0, ls=(0, (4, 3)))
            _ax.text(_mean_nhg, 1.12 * _top, "$r(N+1)/(K+1) = r/p$", color=lk.GREEN, fontsize=11, ha="center", va="bottom")
        else:
            _ax.plot([_mean_nhg, _mean_nhg], [0, 1.06 * _top], color=lk.BLUE, lw=1.0, ls=(0, (4, 3)))
            _ax.plot([_mean_nb, _mean_nb], [0, 1.06 * _top], color=lk.RED, lw=1.0, ls=(0, (4, 3)))
            _ax.annotate("$r(N+1)/(K+1)$", (_mean_nhg, 1.10 * _top), textcoords="offset points", xytext=(-3, 0), color=lk.BLUE, fontsize=11, ha="right", va="bottom")
            _ax.annotate("$r/p$", (_mean_nb, 1.10 * _top), textcoords="offset points", xytext=(3, 0), color=lk.RED, fontsize=11, ha="left", va="bottom")
        return _fig

    lk.prose(
        lk.interactive(_hg_figure(), controls=[hN, hK, hn]),
        lk.interactive(_nhg_figure(), controls=[gN, gK, gr]),
    )
    return


if __name__ == "__main__":
    app.run()
