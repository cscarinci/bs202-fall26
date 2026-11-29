import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 5 · Discrete random variables: pmf, cdf, expectation", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import math
    import sys

    import marimo as mo
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, math, mo


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(5, "Discrete random variables: pmf, cdf, expectation")
    return


@app.cell(hide_code=True)
def _(lk):
    # Helpers of this lecture: pmf stems and step cdfs

    def plain(ax):
        """No top/right spines."""
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)

    def stems(ax, xs, pmf, color=lk.BLUE):
        """A pmf: a thin stem with a dot over every point of the state space."""
        ax.vlines(xs, 0, pmf, color=color, lw=1.0)
        ax.plot(xs, pmf, "o", color=color, ms=4.5, zorder=3)
        ax.set_xticks(xs)
        ax.set_xlim(xs[0] - 0.6, xs[-1] + 0.6)
        ax.set_ylim(0, max(pmf) * 1.25)
        plain(ax)

    def steps(ax, xs, levels, color=lk.BLUE):
        """A step cdf: `levels[k]` is the value on the k-th interval cut out by the points `xs`;
        every step is closed on the left and open on the right."""
        edges = [xs[0] - 1] + list(xs) + [xs[-1] + 1]
        for k, lev in enumerate(levels):
            ax.plot([edges[k], edges[k + 1]], [lev, lev], color=color, lw=1.4)
            if k > 0:
                ax.plot(edges[k], lev, "o", color=color, ms=4.5, zorder=3)
            if k < len(levels) - 1:
                ax.plot(edges[k + 1], lev, "o", color=color, ms=4.5, mfc="white", zorder=3)
        ax.set_xlim(edges[0], edges[-1])
        ax.set_ylim(-0.05, 1.15)
        plain(ax)

    return plain, stems, steps


@app.cell(hide_code=True)
def _(lk, mo):
    # Controls of the interactive figures. They are shown inside their figures, so modules can be moved freely.
    rv_choice = mo.ui.dropdown(["X = largest face", "Y = sum of faces"], value="X = largest face", label="random variable", allow_select_none=False)
    coin_p = lk.slider(steps=sorted([round(0.05 * k, 2) for k in range(1, 20)] + [round(1 / 3, 3)]), value=0.5, label=r"$P(\{H\})$")  # 1/3 is the biased coin of the example
    return coin_p, rv_choice


@app.cell(hide_code=True)
def _(lk, rv_choice):
    # Controls (continued): the range of a and b follows the state space of the chosen random variable
    _lo, _hi = (1, 4) if rv_choice.value.startswith("X") else (2, 8)
    range_a = lk.slider(_lo, _hi, step=1, value=2, label="$a$")
    range_b = lk.slider(_lo, _hi, step=1, value=3, label="$b$")
    return range_a, range_b


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap: random variables on probability spaces
    lk.recap(
        r"$(S, \mathcal{E}, P)$ probability space; &nbsp; random variable = function $X : S \longrightarrow \mathbb{R}$ on the sample space $S$:",
        r"> $\leadsto$ &nbsp; $S_X = \mathrm{Im}(X) \subseteq \mathbb{R}$ (state space)",
        r"> $\leadsto$ &nbsp; $\mathcal{E}_X$ = algebra of subsets of $\mathbb{R}$",
        r"> $\leadsto$ &nbsp; $P_X : \mathcal{E}_X \longrightarrow \mathbb{R}$, &nbsp; $P_X(A) = P(X \in A)$ (probability that the measurement of $X$ is valued in $A$)",
        title="Last time",
        topic="Random variables on probability spaces = measurements on random experiments",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 3.1-3.3")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: pmf
    # section
    lk.section("Probability mass function")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: pmf
    # definition: discrete random variable
    lk.definition(
        r"A random variable $X : S \longrightarrow \mathbb{R}$ is **discrete** if $S_X = \mathrm{Im}(X)$ is a countable set.",
        label="def-discrete",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: pmf
    # definition: pmf
    lk.definition(
        [
            r"The **probability mass function** (pmf) of a discrete random variable $X : S \longrightarrow \mathbb{R}$ is the function $f_X : \mathbb{R} \longrightarrow [0, 1]$ given by",
            r"$$ f_X(x) = P_X(\{x\}) = P(X = x). $$",
        ],
        label="def-pmf",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: pmf
    # consequence: meaning of f_X(x)
    lk.prose(
        r"$\leadsto$ &nbsp; $f_X(x)$ is the probability that $X$ equals $x$.",
        r"$\leadsto$ &nbsp; WMS denotes $f_X(x) = p(x)$.",
    )
    return



@app.cell(hide_code=True)
def _(lk):
    # module: pmf
    # consequences: properties of the pmf
    lk.prose(
        r"""
        $\leadsto$ &nbsp; $f_X$ satisfies:

        > • &nbsp; $f_X(x) \geq 0$ &nbsp; for all $x \in \mathbb{R}$, &nbsp; and &nbsp; $f_X(x) = 0$ &nbsp; for all $x \notin S_X$,

        > • &nbsp; $\displaystyle\sum_{x \in S_X} f_X(x) = 1$,

        > • &nbsp; $\displaystyle\sum_{x \in A \cap S_X} f_X(x) = P_X(A) = P(X \in A)$ &nbsp; for $A \subseteq \mathbb{R}$.
        """,
        r"$\leadsto$ &nbsp; $f_X$ completely determines $P_X$.",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: cdf
    # section
    lk.section("Cumulative distribution function")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: cdf
    # definition: cdf
    lk.definition(
        [
            r"The **cumulative distribution function** (cdf) of a random variable $X : S \longrightarrow \mathbb{R}$ is the function $F_X : \mathbb{R} \longrightarrow [0, 1]$ given by",
            r"$$ F_X(x) = P(X \leq x). $$",
        ],
        label="def-cdf",
    )
    return


@app.cell(hide_code=True)
def _(Figure, lk, steps):
    # module: cdf
    # consequences: general cdf properties vs discrete jump formula, with step-cdf sketch
    _sketch = Figure(figsize=(3.8, 2.4), layout="constrained")
    _ax = _sketch.subplots()
    steps(_ax, [1, 2, 3, 4], [0.0, 0.15, 0.35, 0.75, 1.0])
    lk.arrow(_ax, (3, 0.55), (3, 0.705), lk.GREEN)
    lk.arrow(_ax, (3, 0.55), (3, 0.395), lk.GREEN)
    _ax.text(3.15, 0.55, "$f_X(x)$", color=lk.GREEN, fontsize=12, va="center")
    _ax.text(2.85, 0.29, r"$F_X(x^-)$", color=lk.GREY, fontsize=11, ha="right", va="top")
    _ax.text(2.85, 0.75, r"$F_X(x)$", color=lk.BLUE, fontsize=11, ha="right", va="center")
    _ax.text(4.5, 1.06, "$y = F_X(x)$", color=lk.BLUE, fontsize=12, ha="center", va="bottom")
    _ax.set_xticks([3], ["$x$"])
    _ax.set_yticks([0, 1])
    _ax.set_ylim(-0.05, 1.3)

    lk.prose(
        r"$\leadsto$ &nbsp; $F_X(x)$ is the probability that $X$ is at most $x$.",
        r"""
        $\leadsto$ &nbsp; $F_X$ must satisfy

        > • &nbsp; $F_X(x) \geq 0$,

        > • &nbsp; $F_X(x_1) \leq F_X(x_2)$ &nbsp; for $x_1 \leq x_2$,

        > • &nbsp; $\displaystyle\lim_{x \to -\infty} F_X(x) = 0$, &nbsp; $\displaystyle\lim_{x \to +\infty} F_X(x) = 1$,

        > • &nbsp; $F_X(x) - F_X(x^-) = f_X(x)$ &nbsp; ($F_X(x^-) = \lim_{t \to x^-} F_X(t)$) &nbsp; $\leadsto$ &nbsp; $F_X(x) = \displaystyle\sum_{t \leq x} f_X(t)$.
        """,
        lk.figure(_sketch),
    )
    return


@app.cell(hide_code=True)
def _(Figure, lk, plain, range_a, range_b, rv_choice):
    # module: cdf
    # example: roll two fair 4-sided dice, X = max and Y = sum, with interactive pmf and cdf
    _is_max = rv_choice.value.startswith("X")
    _rv = "X" if _is_max else "Y"
    _counts = {}
    for _i in range(1, 5):
        for _j in range(1, 5):
            _v = max(_i, _j) if _is_max else _i + _j
            _counts[_v] = _counts.get(_v, 0) + 1
    _xs = sorted(_counts)
    _pmf = [_counts[_x] / 16 for _x in _xs]
    _a, _b = range_a.value, range_b.value

    def _F(x):
        return sum(_counts[_v] for _v in _xs if _v <= x)

    _lo, _hi = _xs[0] - 1, _xs[-1] + 1
    _fig = Figure(figsize=(lk.FULL, 3.0), layout="constrained")
    _left, _right = _fig.subplots(1, 2)
    if _a <= _b:
        _left.axvspan(_a - 0.5, _b + 0.5, color=lk.LIGHT, lw=0)
        for _v in (_a - 0.5, _b + 0.5):
            _left.axvline(_v, color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
    _left.vlines(_xs, 0, _pmf, color=lk.BLUE, lw=1.0)
    _left.plot(_xs, _pmf, "o", color=lk.BLUE, ms=4.5, zorder=4)
    _left.set_xlim(_lo, _hi)
    _left.set_ylim(0, max(_pmf) * 1.25)
    _left.set_xticks(_xs)
    _left.set_xlabel("$x$")
    _left.set_ylabel(f"$f_{_rv}(x)$")

    _edges = [_lo] + _xs + [_hi]
    _levels = [0] + [_F(_x) / 16 for _x in _xs]
    for _k, _lev in enumerate(_levels):
        _right.plot([_edges[_k], _edges[_k + 1]], [_lev, _lev], color=lk.BLUE, lw=1.6)
        if _k > 0:
            _right.plot([_edges[_k], _edges[_k]], [_levels[_k - 1], _lev], color=lk.GREY, lw=0.9, ls=(0, (1, 2)))
            _right.plot(_edges[_k], _levels[_k - 1], "o", color=lk.BLUE, ms=4.5, mfc="white", zorder=4)
            _right.plot(_edges[_k], _lev, "o", color=lk.BLUE, ms=4.5, zorder=4)
    _span = _hi - _lo
    _xg = _hi + 0.09 * _span  # the difference F(b) - F(a - 1) is read off on the right of the plot
    if _a <= _b:
        _y0, _y1 = _F(_a - 1) / 16, _F(_b) / 16
        _right.plot([_a, _xg], [_y0, _y0], color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
        _right.plot([_b, _xg], [_y1, _y1], color=lk.GREY, lw=1.0, ls=(0, (4, 3)))
        _cap = 0.02 * _span
        _right.plot([_xg - _cap, _xg + _cap, _xg, _xg, _xg - _cap, _xg + _cap], [_y0, _y0, _y0, _y1, _y1, _y1], color=lk.GREEN, lw=1.6, zorder=3)
        _right.text(_xg + _cap, 1.1, f"$F_{_rv}(b) - F_{_rv}(a - 1)$", color=lk.GREEN, fontsize=12, ha="right", va="bottom")
    _right.set_xlim(_lo, _hi + 0.16 * _span)
    _right.set_ylim(-0.06, 1.12)
    _right.set_xticks(_xs)
    _right.set_xlabel("$x$")
    _right.set_ylabel(f"$F_{_rv}(x)$")
    plain(_left)
    plain(_right)
    _left.set_yticks(sorted(set(_pmf)), [f"${round(_p * 16)}/16$" for _p in sorted(set(_pmf))])
    _right.set_yticks([0.25, 0.5, 0.75, 1], [r"$1/4$", r"$1/2$", r"$3/4$", "$1$"])

    _num = _F(_b) - _F(_a - 1) if _a <= _b else 0
    _readout = (
        lk.table([(rf"$P({_a} \le {_rv} \le {_b})$", rf"${_num}/16 = {_num / 16:.4f}$")])
        if _a <= _b
        else lk.table([("interval", r"set $a \le b$")])
    )

    lk.example(
        [
            r"""
            $S = \{ (i, j) \mid i, j \in \{1, 2, 3, 4\} \}$, &nbsp; $X(i, j) = \max(i, j)$, &nbsp; $Y(i, j) = i + j$.

            For $X$ with $S_X = \{1, 2, 3, 4\}$:
            """,
            lk.rows(
                [
                    (r"$f_X(1) = 1/16$", r"$F_X(1) = 1/16$", r"$X = 1$: &nbsp; $(1, 1)$"),
                    (r"$f_X(2) = 3/16$", r"$F_X(2) = 4/16$", r"$X = 2$: &nbsp; $(1, 2), (2, 2), (2, 1)$"),
                    (r"$f_X(3) = 5/16$", r"$F_X(3) = 9/16$", r"$X = 3$: &nbsp; 5 outcomes with $\max = 3$"),
                    (r"$f_X(4) = 7/16$", r"$F_X(4) = 1$", r"$X = 4$: &nbsp; 7 outcomes with $\max = 4$"),
                ],
                indent=1,
            ),
            r"Outside $S_X$: &nbsp; $f_X(5) = f_X(3/2) = f_X(-\pi) = 0$, &nbsp; while $F_X(-\pi) = 0$, $F_X(3/2) = 1/16$, $F_X(5) = 1$.",
            lk.interactive(_fig, controls=[rv_choice, range_a, range_b], readout=_readout),
        ],
        title="Rolling Two Fair 4-Sided Dice",
        label="ex-dice",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # section
    lk.section("Expectation and moments")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # motivation: summarize pmfs into numbers
    lk.prose(
        r"""
        $\leadsto$ &nbsp; pmf of a discrete random variable $X : S \longrightarrow \mathbb{R}$ gives the relative frequency of a result $x$ over infinitely many independent measurements

        $\leadsto$ &nbsp; to study their properties, it is useful to summarize the main characteristics of pmfs into certain numbers (mean, variance, …)

        > $\leadsto$ &nbsp; expectations of $X$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # definition: expectation of u(X)
    lk.definition(
        [
            r"Let $X$ be a discrete random variable with pmf $f_X$.",
            r"Given any function $u : \mathbb{R} \longrightarrow \mathbb{R}$, the **expectation** of $u(X) = u \circ X : S \longrightarrow \mathbb{R}$ is",
            r"$$ E[u(X)] = \sum_{x \in S_X} u(x) \, f_X(x). $$",
        ],
        label="def-expectation",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # example: the expectation of the maximum of two dice
    lk.example(
        r"""
        $X(i, j) = \max(i, j)$ on two fair 4-sided dice:

        > $\leadsto$ &nbsp; $E[X] = \displaystyle\sum_{x=1}^{4} x \, f_X(x) = 1 \cdot \frac{1}{16} + 2 \cdot \frac{3}{16} + 3 \cdot \frac{5}{16} + 4 \cdot \frac{7}{16} = \frac{50}{16} = 3.125$.
        """,
        label="ex-max-mean",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # example: game with a die
    lk.example(
        [
            r"""
            Game: pay 3000 won to roll a 6-sided die, and receive 1000 won times the face value $X$.

            > How much do you expect to win?
            """,
            lk.gap(),
            r"Fair die: &nbsp; $E[1000 X - 3000] = \displaystyle\sum_{x=1}^{6} (1000 x - 3000) \cdot \frac{1}{6} = 500$.",
            r"""
            Unfair die with $f_X(1) = f_X(2) = f_X(3) = \frac{1}{3}$ and $f_X(4) = f_X(5) = f_X(6) = 0$:

            $$
            \begin{aligned}
            E[1000 X - 3000] &= \sum_{x=1}^{3} (1000 x - 3000) \cdot \frac{1}{3} + \sum_{x=4}^{6} (1000 x - 3000) \cdot 0\\
            &= -1000.
            \end{aligned}
            $$
            """,
        ],
        label="ex-game",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # definition: mean, variance, and skewness
    lk.definition(
        [
            r"For a discrete random variable $X$:",
            r"- **mean** &nbsp; $\mu_X = E[X] = \displaystyle\sum_{x \in S_X} x \, f_X(x)$,",
            r"- **variance** &nbsp; $\sigma_X^2 = \mathrm{Var}(X) = E[(X - \mu_X)^2] = \displaystyle\sum_{x \in S_X} (x - \mu_X)^2 f_X(x)$,",
            r"- **skewness** &nbsp; $\gamma_X = \mathrm{Skew}(X) = E\!\left[\left(\dfrac{X - \mu_X}{\sigma_X}\right)^3\right]$.",
        ],
        title="Mean, Variance, and Skewness",
        label="def-moments",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: expectation
    # consequence: interpretation of mean, variance, standard deviation, and skewness
    lk.prose(r"$\leadsto$ &nbsp; $\mu_X$ measures the “center”, $\sigma_X^2$ measures the “width” ($\sigma_X$ = standard deviation), and $\gamma_X$ measures “symmetry” around the center.")
    return


@app.cell(hide_code=True)
def _(Figure, coin_p, lk, math, plain, stems):
    # module: expectation
    # example: toss a coin 4 independent times, pmf with mean, standard deviation, and live moments readout
    _p, _n = coin_p.value, 4
    _xs = list(range(_n + 1))
    _f = [math.comb(_n, _k) * _p**_k * (1 - _p) ** (_n - _k) for _k in _xs]
    _mu = _n * _p
    _var = _n * _p * (1 - _p)
    _sd = math.sqrt(_var)
    _skew = (1 - 2 * _p) / _sd

    _live = Figure(figsize=(5.6, 3.3), layout="constrained")
    _ax = _live.subplots()
    stems(_ax, _xs, _f)
    _ax.set_ylim(-0.28, 1.05)
    _ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0], ["$0$", "$0.2$", "$0.4$", "$0.6$", "$0.8$", "$1$"])
    _ax.spines["bottom"].set_visible(False)
    _ax.spines["left"].set_bounds(0, 1.0)
    _ax.tick_params(axis="x", length=0)
    _ax.axhline(0, color="black", lw=0.8)
    _y = -0.15
    _ax.plot([_mu - _sd, _mu + _sd], [_y, _y], color=lk.GREY, lw=1.4)
    for _e in (_mu - _sd, _mu + _sd):
        _ax.plot([_e, _e], [_y - 0.018, _y + 0.018], color=lk.GREY, lw=1.4)
    _ax.plot(_mu, _y, "o", color=lk.GREEN, ms=6, zorder=3)
    _ax.text(_mu, _y - 0.025, r"$\mu_X$", color=lk.GREEN, ha="center", va="top", fontsize=12)
    if _sd >= 0.65:
        for _c in (_mu - _sd / 2, _mu + _sd / 2):
            _ax.text(_c, _y + 0.025, r"$\sigma_X$", color=lk.GREY, ha="center", va="bottom", fontsize=12)
    else:
        _c = _mu + _sd / 2 if _mu <= 2 else _mu - _sd / 2
        _ax.text(_c, _y + 0.025, r"$\sigma_X$", color=lk.GREY, ha="center", va="bottom", fontsize=12)
    _ax.set_xlabel("$x$")
    _ax.set_ylabel("$f_X(x)$")
    plain(_ax)

    _readout = lk.table(
        [
            (r"$\mu_X$", rf"${_mu:.3f}$"),
            (r"$\sigma_X^2$", rf"${_var:.3f}$"),
            (r"$\gamma_X$", rf"${_skew:.3f}$"),
        ]
    )

    lk.example(
        [
            r"Toss a coin 4 independent times, &nbsp; $X$ = number of heads.",
            lk.side(
                r"""
                fair coin: $P(\{H\}) = P(\{T\}) = \frac{1}{2}$

                > $\leadsto$ &nbsp; $\mu_X = E[X] = 2$

                > $\leadsto$ &nbsp; $\sigma_X^2 = E[(X - 2)^2] = 1$

                > $\leadsto$ &nbsp; $\gamma_X = E\!\left[ \left( \dfrac{X - 2}{1} \right)^3 \right] = 0$
                """,
                r"""
                biased coin: $P(\{H\}) = \frac{1}{3}$, $P(\{T\}) = \frac{2}{3}$

                > $\leadsto$ &nbsp; $\mu_X = E[X] = 4/3$

                > $\leadsto$ &nbsp; $\sigma_X^2 = E[(X - 4/3)^2] = 8/9$

                > $\leadsto$ &nbsp; $\gamma_X = E\!\left[ \left( \dfrac{X - 4/3}{\sqrt{8/9}} \right)^3 \right] = \dfrac{1}{\sqrt{8}}$
                """,
            ),
            lk.interactive(_live, controls=[coin_p], readout=_readout),
        ],
        label="ex-coin-moments",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linearity
    # theorem: linearity of expectation
    lk.theorem(
        r"""
        Let $X$ be a discrete random variable, $u, v : \mathbb{R} \longrightarrow \mathbb{R}$ functions, and $a, b, c \in \mathbb{R}$ constants. Then

        $$
        \begin{aligned}
        E[a \, u(X) + b \, v(X)] &= a \, E[u(X)] + b \, E[v(X)],\\[6pt]
        E[c] &= c.
        \end{aligned}
        $$
        """,
        title="Linearity of Expectation",
        label="thm-linearity",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linearity
    # corollary: variance formula
    lk.corollary(r"$$ \sigma_X^2 = E[X^2] - E[X]^2. $$", label="cor-variance")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linearity
    # proof
    lk.proof(
        r"""
        $$
        \begin{aligned}
        E[(X - \mu_X)^2] &= E[X^2 - 2 \mu_X X + \mu_X^2]\\
        &= E[X^2] - 2 \mu_X E[X] + \mu_X^2\\
        &= E[X^2] - E[X]^2.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linearity
    # example: the variance of the number of heads in 4 independent tosses of a fair coin
    lk.example(
        r"""
        Flip a fair coin 4 independent times, &nbsp; $X$ = number of heads:

        > $\leadsto$ &nbsp; $E[X] = 0 \cdot \dfrac{1}{16} + 1 \cdot \dfrac{4}{16} + 2 \cdot \dfrac{6}{16} + 3 \cdot \dfrac{4}{16} + 4 \cdot \dfrac{1}{16} = \dfrac{32}{16} = 2$ $\rule[-0.9em]{0pt}{2.6em}$

        > $\leadsto$ &nbsp; $E[X^2] = 0^2 \cdot \dfrac{1}{16} + 1^2 \cdot \dfrac{4}{16} + 2^2 \cdot \dfrac{6}{16} + 3^2 \cdot \dfrac{4}{16} + 4^2 \cdot \dfrac{1}{16} = \dfrac{80}{16} = 5$ $\rule[-0.9em]{0pt}{2.6em}$

        > > $\Longrightarrow$ &nbsp; $\sigma_X^2 = E[X^2] - E[X]^2 = 5 - 2^2 = 1$.
        """,
        label="ex-coin-variance",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # section
    lk.section("Practice")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # exercise: pmf from a cdf
    lk.exercise(
        [
            r"Suppose $X$ has state space $S_X = \{0, 1, 2, 3, 4\}$ with cdf $F_X(0) = 0.1$, $F_X(1) = 0.35$, $F_X(2) = 0.65$, $F_X(3) = 0.9$, $F_X(4) = 1$.",
            r"a) Find the pmf $f_X$.",
            r"b) Compute $P(X > 2)$ and $P(1 \leq X \leq 3)$.",
        ],
        label="ex-practice-1",
    )
    return


if __name__ == "__main__":
    app.run()
