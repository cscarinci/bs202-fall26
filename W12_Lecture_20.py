import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 20 · Confidence intervals", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(20, "Confidence intervals")
    return


@app.cell(hide_code=True)
def _(Figure, lk):
    # Helper of this lecture: the sketch of an interval of half-width eps = 19.6 on the number line,
    # around mu (fixed at 50) or around M_4; the interval is red when it misses mu

    def interval(around, m4=56.0, eps=19.6, mu=50.0):
        fig = Figure(figsize=(6.4, 1.25))
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set_xlim(-6, 106)
        ax.set_ylim(-0.75, 0.75)
        ax.axis("off")

        def name(x, y, text, color, va):
            ax.annotate(text, (x, y), textcoords="offset points", xytext=(0, 9 if va == "bottom" else -9), ha="center", va=va, color=color, fontsize=13, zorder=10)

        lk.arrow(ax, (-4, 0), (104, 0), "black", lw=0.9)
        centre, sym = (mu, r"\mu") if around == "mu" else (m4, "M_4")
        color = lk.RED if abs(centre - mu) > eps else lk.BLUE
        ax.plot([centre - eps, centre + eps], [0, 0], color=color, lw=2.2, solid_capstyle="butt", zorder=3)
        for x in (centre - eps, centre + eps):
            ax.plot([x, x], [-0.16, 0.16], color=color, lw=1.6, zorder=3)
        ax.plot(mu, 0, "o", color=lk.RED, ms=5, zorder=5)
        ax.plot(m4, 0, "o", color=lk.GREEN, ms=5, zorder=5)
        ends = "top" if around == "mu" else "bottom"
        name(centre - eps, 0.16 if ends == "bottom" else -0.16, rf"${sym}-\varepsilon$", color, ends)
        name(centre + eps, 0.16 if ends == "bottom" else -0.16, rf"${sym}+\varepsilon$", color, ends)
        name(m4, 0.1, "$M_4$", lk.GREEN, "bottom")
        name(mu, -0.1, r"$\mu$", lk.RED, "top")
        return fig

    return (interval,)


@app.cell(hide_code=True)
def _(lk):
    # Controls of the interactive figures. They are shown inside their figures, so modules can be moved freely.
    m4 = lk.slider(20, 80, step=1, value=56, label="$M_4$")
    return (m4,)


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"$X_1,\dots,X_n\sim f_X$ iid with unknown parameter $\theta$, and estimator $\hat\theta_n=u(X_1,\dots,X_n)$:",
        r"""
        $$
        \begin{aligned}
        \mathrm{Bias}(\hat\theta_n) &= E[\hat\theta_n-\theta], && (\text{expected error})\\[6pt]
        \mathrm{SE}(\hat\theta_n) &= \sqrt{\mathrm{Var}(\hat\theta_n)}, && (\text{typical error range for unbiased estimators})\\[6pt]
        \mathrm{MSE}(\hat\theta_n) &= E\big[(\hat\theta_n-\theta)^2\big]=\mathrm{Bias}(\hat\theta_n)^2+\mathrm{SE}(\hat\theta_n)^2. && (\text{square of typical error range for any estimator})
        \end{aligned}
        $$
        """,
        r"""
        If $\mathrm{Bias}(\hat\theta_n)\to 0$ and $\mathrm{SE}(\hat\theta_n)\to 0$ as $n\to\infty$ $\big(\!\Longleftrightarrow\ \mathrm{MSE}(\hat\theta_n)\to 0\big)$, then

        $$
        P\big(|\hat\theta_n-\theta|\ge\varepsilon\big)\longrightarrow 0 \;\text{ as }\; n\to\infty \qquad \forall\,\varepsilon>0.
        $$

        > $\leadsto$ &nbsp; $\hat\theta_n$ has arbitrarily large probability of being arbitrarily close to $\theta$ for sufficiently large sample size $n$

        > $\leadsto$ &nbsp; $\hat\theta_n$ is a **consistent estimator** for $\theta$ (a good estimator!)
        """,
        title="Last time",
        topic="Estimators, bias, SE, and MSE",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 8.5-8.7")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: exact ci
    # section
    lk.section("Confidence intervals for a normal mean")
    return


@app.cell(hide_code=True)
def _(interval, lk, m4):
    # module: exact ci
    # example: midterm scores, the interval around mu and the interval around M_4
    _lo, _hi = m4.value - 19.6, m4.value + 19.6
    _hit = "yes" if _lo <= 50 <= _hi else "no"
    lk.example(
        [
            r"""
            Midterm scores $X\sim\mathcal N(\mu,20^2)$, $\mu$ unknown.

            > Given 4 scores $X_1=30$, $X_2=54$, $X_3=62$, $X_4=78$ &nbsp; $\Longrightarrow$ &nbsp; $M_4=56$.

            > How close is $M_4$ to $\mu$, and with what probability?

            $M_4=\dfrac{X_1+X_2+X_3+X_4}{4}\sim\mathcal N\Big(\mu,\underbrace{\dfrac{20^2}{4}}_{\mathclap{\footnotesize 10^2=\mathrm{SE}(M_4)^2}}\Big)$

            > $\Longrightarrow$ &nbsp; since $X$ is normal, $Z_4=\dfrac{M_4-\mu}{\mathrm{SE}(M_4)}\sim\mathcal N(0,1)$

            For any $z > 0$, setting the **error threshold** $\varepsilon = z\,\mathrm{SE}(M_4)$ and **confidence level** $1-\alpha = \Phi(z) - \Phi(-z) = 2\Phi(z) - 1$:

            $$
            \begin{aligned}
            1-\alpha = P(|Z_4|\le z)
            &= P\big(|M_4-\mu|\le\varepsilon\big) \\
            &= P\big(M_4\in[\mu-\varepsilon,\,\mu+\varepsilon]\big) \\
            &= P\big(\mu\in[M_4-\varepsilon,\,M_4+\varepsilon]\big).
            \end{aligned}
            $$

            **Given $\varepsilon = 20$**, so $z = 2$:

            > $\Longrightarrow$ &nbsp; $1-\alpha = 2\Phi(2)-1 \approx 95.4\%$ chance that $M_4\in[\mu-20,\,\mu+20]$.

            > $\leadsto$ &nbsp; Observing $M_4=56$ alone doesn't locate $\mu$ from $[\mu-20,\mu+20]$.
            """,
            lk.figure(interval("mu"), caption=r"$P\big(M_4\in[\mu-\varepsilon,\mu+\varepsilon]\big)=1-\alpha$"),
            lk.gap(),
            r"""
            **Given $1-\alpha = 95\%$:**

            > $\Longrightarrow$ &nbsp; $\varepsilon = \Phi^{-1}(1-\alpha/2)\,\mathrm{SE}(M_4) = 10\,\Phi^{-1}(0.975) \approx 19.6$.

            > $\Longrightarrow$ &nbsp; $P\big(\mu\in[M_4-19.6,\,M_4+19.6]\big) = 95\%$.

            > $\leadsto$ &nbsp; With $M_4 = 56$, $[36.4,\,75.6]$ is a $95\%$ confidence interval for $\mu$.
            """,
            lk.interactive(
                interval("M4", m4=m4.value),
                controls=[m4],
                readout=lk.table([(r"$[M_4-19.6,\,M_4+19.6]$", rf"$[{_lo:.1f},\,{_hi:.1f}]$"), (r"contains $\mu=50$?", _hit)]),
                caption=r"$P\big(\mu\in[M_4-\varepsilon,M_4+\varepsilon]\big)=1-\alpha$",
            ),
        ],
        label="ex-midterm-ci",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: exact ci
    # remark: different data, different interval
    lk.remark(
        r"""
        Different sample data $X_i=x_i$ give a different sample mean $M_4=m_4$,
        and hence a different realized interval $[m_4-\varepsilon,m_4+\varepsilon]$ at the same confidence level $1-\alpha$.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: exact ci
    # definition: confidence interval
    lk.definition(
        r"""
        Given $X_1,\dots,X_n\sim f_X$ iid with unknown parameter $\theta$,
        a **confidence interval** for $\theta$ at level $1-\alpha$ is a pair of statistics

        $$
        L_n=\ell(X_1,\dots,X_n),\quad U_n=u(X_1,\dots,X_n)
        $$

        such that

        $$
        P(L_n\le\theta\le U_n)=1-\alpha.
        $$
        """,
        label="def-ci",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: exact ci
    # example: midterm scores, L_4 and U_4
    lk.example(
        r"""
        For $X_1,\dots,X_4\sim\mathcal N(\mu,20^2)$:

        $$
        L_4=M_4-z_{1-\alpha/2}\,\mathrm{SE}(M_4),\qquad U_4=M_4+z_{1-\alpha/2}\,\overbrace{\mathrm{SE}(M_4)}^{\footnotesize\sigma/\sqrt n=10},
        $$

        where $z_{1-\alpha/2}=\Phi^{-1}(1-\alpha/2)$.
        """,
        label="ex-midterm-lu",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: large-sample ci
    # section
    lk.section("Large-sample confidence intervals")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: large-sample ci
    # remark: known sigma, and the CLT
    lk.remark(
        r"""
        For $X_1,\dots,X_n\sim\mathcal N(\mu,\sigma^2)$ iid with known $\sigma^2>0$,
        the exact margin is $\varepsilon=z_{1-\alpha/2}\,\mathrm{SE}(M_n)$ since

        $$
        Z_n=\frac{M_n-\mu}{\sigma/\sqrt n}=\frac{M_n-\mu}{\mathrm{SE}(M_n)}\sim\mathcal N(0,1).
        $$

        For non-normal $X$, the CLT gives $P(Z_n\le z)\longrightarrow\Phi(z)$ as $n\to\infty$.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: large-sample ci
    # remark: unknown sigma
    lk.remark(
        [
            r"When $\sigma$ is unknown, the margin $\varepsilon=z_{1-\alpha/2}\,\sigma/\sqrt n$ cannot be computed directly, even for $X\sim\mathcal N(\mu,\sigma^2)$.",
            r"For large $n$, we replace $\sigma^2$ by the consistent estimator $S_n^2$.",
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: large-sample ci
    # theorem: large-sample confidence interval for the mean
    lk.theorem(
        r"""
        For any population $X$ with $E[X]=\mu$ and $\mathrm{Var}(X)=\sigma^2>0$, both unknown,

        $$
        \left[M_n-z_{1-\alpha/2}\frac{S_n}{\sqrt n},\ M_n+z_{1-\alpha/2}\frac{S_n}{\sqrt n}\right]
        $$

        is an approximate confidence interval for $\mu$ at level $1-\alpha$ for sufficiently large $n$:

        $$
        P\left(M_n-z_{1-\alpha/2}\frac{S_n}{\sqrt n}\le\mu\le M_n+z_{1-\alpha/2}\frac{S_n}{\sqrt n}\right)\longrightarrow 1-\alpha \;\text{ as }\; n\to\infty.
        $$
        """,
        title="Large-Sample Confidence Interval",
        label="thm-large-sample",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: poll
    # example: poll, the confidence interval for p
    lk.example(
        [
            r"""
            Let $p$ be the fraction of all voters who support A, and define

            $$
            X=\begin{cases}
            1, & \text{if supports A},\\
            0, & \text{otherwise}.
            \end{cases}
            $$

            > $X_1,\dots,X_n\sim\mathrm{Binom}(1,p)$ iid with $\mu=p$ and $\sigma^2=p(1-p)$, both unknown.

            > $\hat p=M_n$ is the fraction of polled voters who support A.

            > $\hat p(1-\hat p)=\hat\sigma_n^2=\dfrac{n-1}{n}\,S_n^2$ is the biased sample variance.

            $$
            \Longrightarrow\quad \left[\hat p-z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n-1}},\ \hat p+z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n-1}}\right].
            $$

            With $n=1000$ and $540$ supporters: &nbsp; $\hat p=0.54$, &nbsp; $\sqrt{\dfrac{\hat p(1-\hat p)}{n-1}}\approx 0.0158$.
            """,
            lk.rows(
                [
                    (r"$1-\alpha=95\%$", r"$\Longrightarrow$", r"$z_{1-\alpha/2}\approx 1.96$", r"$\Longrightarrow$", r"$\varepsilon\approx 0.031$, &nbsp; $[0.54\pm 0.031]$"),
                    (r"$1-\alpha=99\%$", r"$\Longrightarrow$", r"$z_{1-\alpha/2}\approx 2.58$", r"$\Longrightarrow$", r"$\varepsilon\approx 0.041$, &nbsp; $[0.54\pm 0.041]$"),
                ],
                indent=1,
            ),
        ],
        title="Poll",
        label="ex-poll-ci",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: poll
    # consequence: confidence against error
    lk.prose(r"At fixed $n$: higher confidence &nbsp; $\Longleftrightarrow$ &nbsp; wider margin of error, since $z_{1-\alpha/2}$ grows with $1-\alpha$.")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: poll
    # example: how many voters
    lk.example(
        [
            r"""
            How many voters are needed for a given margin $\varepsilon$ and confidence level $1-\alpha$?

            Since $0\le\hat p\le 1$, we have $\hat p(1-\hat p)\le\underbrace{1/4}_{\mathclap{\footnotesize\text{worst case}}}$, so

            $$
            z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n-1}}\le \frac{z_{1-\alpha/2}}{2\sqrt{n-1}}\le\varepsilon
            \quad\Longleftarrow\quad n-1\ge\left(\frac{z_{1-\alpha/2}}{2\varepsilon}\right)^2.
            $$
            """,
            lk.rows(
                [
                    (r"$\varepsilon=3.1\%$, $1-\alpha=95\%$", r"$\Longrightarrow$", r"$n-1\ge\left(\dfrac{1.96}{2\times 0.031}\right)^2\approx 999.4$", r"$\Longrightarrow$", r"$n\ge 1001$"),
                    (r"$\varepsilon=1.55\%$, $1-\alpha=95\%$", r"$\Longrightarrow$", r"$n-1\ge\left(\dfrac{1.96}{2\times 0.0155}\right)^2\approx 3997.5$", r"$\Longrightarrow$", r"$n\ge 3999$"),
                ],
                indent=1,
            ),
            r"$\therefore$ &nbsp; To halve the margin at the same confidence level, we need 4 times as many voters.",
        ],
        label="ex-poll-size",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # section
    lk.section("Confidence intervals from general estimators")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # remark: what M_n had
    lk.remark(
        r"""
        We mainly considered $M_n$ which

        > 1\) &nbsp; is unbiased,

        > 2\) &nbsp; has simple standard error,

        > 3\) &nbsp; satisfies the CLT!

        For other statistics $\hat\theta_n$, we need

        > a) &nbsp; some asymptotic behavior as $n\to\infty$,

        > b) &nbsp; some knowledge about bias and standard error.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # definition: asymptotically normal
    lk.definition(
        r"""
        An estimator $\hat\theta_n$ is **asymptotically normal** if, for all $z\in\mathbb R$,

        $$
        P\Bigg(\underbrace{\frac{\hat\theta_n-E[\hat\theta_n]}{\mathrm{SE}(\hat\theta_n)}}_{\mathclap{\footnotesize\text{standard score of }\hat\theta_n}}\le z\Bigg)\longrightarrow\Phi(z) \;\text{ as }\; n\to\infty.
        $$
        """,
        label="def-asymptotically-normal",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # consequence: other asymptotic behaviors
    lk.prose(
        r"$\leadsto$ &nbsp; other asymptotic behaviors give rise to different relations between margins of error $\varepsilon=z\,\mathrm{SE}(\hat\theta_n)$ and confidence levels $1-\alpha=\Phi(z)-\Phi(-z)$."
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # theorem: confidence interval from an asymptotically normal estimator
    lk.proposition(
        r"""
        If $\hat\theta_n$ is asymptotically normal with known $\mathrm{SE}(\hat\theta_n)=A_n$ and $\mathrm{Bias}(\hat\theta_n)=B_n$, then

        $$
        \left[\hat\theta_n-B_n-z_{1-\alpha/2}A_n,\ \hat\theta_n-B_n+z_{1-\alpha/2}A_n\right]
        $$

        is an approximate confidence interval for $\theta$ at level $1-\alpha$ for sufficiently large $n$.
        """,
        label="thm-asymptotic-ci",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: other estimators
    # remark: unknown SE and bias
    lk.remark(
        r"If $\mathrm{SE}(\hat\theta_n)=A_n$ and $\mathrm{Bias}(\hat\theta_n)=B_n$ are unknown, we need appropriate estimators for $A_n$ and $B_n$, which are not guaranteed to exist in general."
    )
    return


if __name__ == "__main__":
    app.run()
