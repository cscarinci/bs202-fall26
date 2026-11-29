import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 24 · Two-sample hypothesis testing", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo
    import numpy as np
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(24, "Two-sample hypothesis testing")
    return


@app.cell(hide_code=True)
def _(Figure, lk, np):
    def thermometer_comparison_sketch():
        x = np.array([14.2, 19.8, 23.5, 28.1, 33.6, 38.0, 42.7, 47.9])
        y = np.array([14.6, 20.0, 24.0, 28.2, 33.9, 38.6, 42.9, 48.4])
        d = y - x
        idx = np.arange(1, len(x) + 1)

        fig = Figure(figsize=(7.2, 3.0), layout="constrained")
        ax1, ax2 = fig.subplots(1, 2)

        # Left panel: paired differences d_i = y_i - x_i
        ax1.axhline(0, color="black", lw=0.9)
        ax1.axhline(d.mean(), color=lk.RED, lw=1.4, ls=(0, (4, 3)))
        ax1.vlines(idx, 0, d, color=lk.BLUE, lw=1.8)
        ax1.plot(idx, d, "o", color=lk.BLUE, ms=5.5)
        ax1.text(4.5, d.mean() + 0.04, r"$M_8^D = 0.35$", color=lk.RED, fontsize=11, ha="center", va="bottom")
        ax1.set_title("Paired differences $d_i = y_i - x_i$", fontsize=11.5)
        ax1.set_xlabel("measurement $i$", fontsize=10.5)
        ax1.set_ylabel(r"$d_i$", fontsize=11, rotation=0, labelpad=10)
        ax1.set_xticks(idx)
        ax1.set_xlim(0.4, 8.6)
        ax1.set_ylim(-0.08, 0.72)
        ax1.spines["top"].set_visible(False)
        ax1.spines["right"].set_visible(False)

        # Right panel: raw temperatures treated as two independent groups
        ax2.plot(x, np.full_like(x, 0.25), "o", color=lk.BLUE, ms=5.5, label="A ($x_i$)")
        ax2.plot(y, np.full_like(y, -0.25), "s", color=lk.RED, ms=5.0, label="B ($y_i$)")
        ax2.plot([x.mean(), x.mean()], [0.08, 0.42], color=lk.BLUE, lw=2.0)
        ax2.plot([y.mean(), y.mean()], [-0.42, -0.08], color=lk.RED, lw=2.0)
        ax2.text(x.mean(), 0.48, r"$M_8^X \approx 30.98$", color=lk.BLUE, fontsize=10.5, ha="center", va="bottom")
        ax2.text(y.mean(), -0.48, r"$M_8^Y \approx 31.33$", color=lk.RED, fontsize=10.5, ha="center", va="top")
        ax2.set_title("Treated as independent samples", fontsize=11.5)
        ax2.set_xlabel("temperature", fontsize=10.5)
        ax2.set_yticks([-0.25, 0.25])
        ax2.set_yticklabels(["B", "A"], fontsize=11)
        ax2.set_xlim(10, 52)
        ax2.set_ylim(-0.85, 0.85)
        ax2.spines["top"].set_visible(False)
        ax2.spines["right"].set_visible(False)
        return fig

    return (thermometer_comparison_sketch,)


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"""
        p-values: measure how strongly the data reject $H_0$, given $(T, R_\alpha)$

        > $\leadsto$ &nbsp; reject $H_0$ at level $\alpha \Longleftrightarrow p \le \alpha$

        $t$-tests for $\mu$: $\displaystyle T = \frac{M_n - \mu_0}{S_n / \sqrt{n}}$, &nbsp; $R_\alpha = \lbrace |t| \ge t_{n-1, 1-\alpha/2} \rbrace$ (no knowledge about $\sigma^2$ needed).

        If $X_1, \dots, X_n \sim \mathcal{N}(\mu, \sigma^2)$ iid, then

        $$
        Z_n = \frac{M_n - \mu}{\sigma / \sqrt{n}} \sim \mathcal{N}(0, 1), \qquad T_n = \frac{M_n - \mu}{S_n / \sqrt{n}} \sim t_{n-1}
        $$

        are both independent of $\mu$ and $\sigma^2$, so they can be used to define test statistics.
        """,
        title="Last time",
        topic="p-values and t-tests",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 10.3, 10.8, 12.3")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: paired samples
    # lead-in
    lk.prose(
        r"""
        Given two random variables $X, Y$ with unknown means $E[X] = \mu_X$ and $E[Y] = \mu_Y$, how do we test

        $$
        H_0 = \text{“}\mu_X = \mu_Y\text{”} \qquad \text{against} \qquad H_1 = \text{“}\mu_X \neq \mu_Y\text{”}\,?
        $$

        The test depends on how the data are collected:

        - **paired samples** (data collected together in pairs $(X_i, Y_i)$),
        - **independent samples** (data collected independently from $X$ and $Y$).
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: paired samples
    # section
    lk.section("Paired samples")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: paired samples
    # setup
    lk.prose(
        r"""
        Suppose $(X_1, Y_1), \dots, (X_n, Y_n) \sim f_{X,Y}$ iid from a joint distribution ($X$ and $Y$ may be dependent).

        Define the paired differences $D_i = Y_i - X_i$:

        $$
        \begin{aligned}
        &\Longrightarrow \quad D_1, \dots, D_n \sim f_D \text{ iid, with } D = Y - X, \\[4pt]
        &\Longrightarrow \quad \mu_D = E[D] = E[Y] - E[X] = \mu_Y - \mu_X.
        \end{aligned}
        $$

        Thus $H_0 = \text{“}\mu_X = \mu_Y\text{”}$ is equivalent to $H_0 = \text{“}\mu_D = 0\text{”}$, so paired-sample hypothesis testing reduces directly to one-sample hypothesis testing on $D_1, \dots, D_n$:

        **If $\sigma_X^2, \sigma_Y^2$ and $\sigma_{X,Y}$ are known**, then $\sigma_D^2 = \mathrm{Var}(Y - X) = \sigma_X^2 + \sigma_Y^2 - 2\sigma_{X,Y}$ is known $\leadsto$ **$z$-test**:

        $$
        Z = \frac{M_n^Y - M_n^X}{\sqrt{\dfrac{\sigma_X^2 + \sigma_Y^2 - 2\sigma_{X,Y}}{n}}} = \frac{M_n^D}{\sigma_D / \sqrt{n}}, \qquad R_\alpha = \lbrace |z| \ge z_{1-\alpha/2} \rbrace.
        $$

        **If $\sigma_X^2, \sigma_Y^2$ or $\sigma_{X,Y}$ is unknown**, then $\sigma_D^2$ is unknown $\leadsto$ **paired $t$-test**:

        $$
        T = \frac{M_n^D}{S_n^D / \sqrt{n}}, \qquad R_\alpha = \lbrace |t| \ge t_{n-1, 1-\alpha/2} \rbrace.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: paired samples
    # example: thermometers
    lk.example(
        r"""
        Let $X, Y$ be temperatures measured on the same objects with thermometers A and B:

        | $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
        |:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
        | $x_i$ | $14.2$ | $19.8$ | $23.5$ | $28.1$ | $33.6$ | $38.0$ | $42.7$ | $47.9$ |
        | $y_i$ | $14.6$ | $20.0$ | $24.0$ | $28.2$ | $33.9$ | $38.6$ | $42.9$ | $48.4$ |
        | $d_i$ | $0.4$ | $0.2$ | $0.5$ | $0.1$ | $0.3$ | $0.6$ | $0.2$ | $0.5$ |

        This is a paired sample of size $n = 8$. We test

        $$
        H_0 = \text{“}\mu_D = 0\text{”} \quad (\text{no systematic difference between A and B}) \qquad \text{vs} \qquad H_1 = \text{“}\mu_D \neq 0\text{”}.
        $$

        From the differences $d_i$,

        $$
        \begin{aligned}
        &M_8^D = 0.35, \qquad (S_8^D)^2 \approx 0.031, \\[4pt]
        &\Longrightarrow \quad T \approx \frac{0.35}{\sqrt{0.031} / \sqrt{8}} \approx 5.6, \\[4pt]
        &\Longrightarrow \quad p = 2\Big(1 - \underbrace{P(T < 5.6; \mu_D = 0)}_{\mathclap{\text{cdf of } t_7 \text{ (7 dof)}}}\Big) \approx 2(1 - 0.9996) \approx 0.08\%.
        \end{aligned}
        $$

        $\leadsto$ &nbsp; strong evidence of a systematic difference: under $H_0$, only about $0.08\%$ of data sets with $n = 8$ would give $|T| \ge 5.6$.
        """,
        title="Thermometers",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # section
    lk.section("Independent samples")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # setup
    lk.prose(
        r"""
        Now suppose $X_1, \dots, X_n \sim f_X$ iid and $Y_1, \dots, Y_m \sim f_Y$ iid, with $X_i$ and $Y_j$ independent for all $i = 1, \dots, n$ and $j = 1, \dots, m$.

        $\leadsto$ &nbsp; $n$ and $m$ can be distinct! Even if $n = m$, there is no meaningful pairing between $X_i$ and $Y_j$, so we cannot define differences $D_k$.

        Let $\mu_X = E[X]$, $\sigma_X^2 = \mathrm{Var}(X)$, $\mu_Y = E[Y]$, $\sigma_Y^2 = \mathrm{Var}(Y)$. By independence, $\sigma_{X,Y} = \mathrm{Cov}(X, Y) = 0$, so

        $$
        E[M_m^Y - M_n^X] = \mu_Y - \mu_X, \qquad \mathrm{Var}(M_m^Y - M_n^X) = \frac{\sigma_X^2}{n} + \frac{\sigma_Y^2}{m}.
        $$

        **If $\sigma_X^2$ and $\sigma_Y^2$ are known** $\leadsto$ **two-sample $z$-test**:

        $$
        Z = \frac{M_m^Y - M_n^X}{\sqrt{\dfrac{\sigma_X^2}{n} + \dfrac{\sigma_Y^2}{m}}}, \qquad R_\alpha = \lbrace |z| \ge z_{1-\alpha/2} \rbrace.
        $$

        **If $\sigma_X^2$ or $\sigma_Y^2$ is unknown**, replacing them by $(S_n^X)^2$ and $(S_m^Y)^2$ gives

        $$
        T = \frac{M_m^Y - M_n^X}{\sqrt{\dfrac{(S_n^X)^2}{n} + \dfrac{(S_m^Y)^2}{m}}},
        $$

        whose distribution under $H_0$ still depends on the unknown $\sigma_X^2$ and $\sigma_Y^2$, even when $X$ and $Y$ are normal (so there is no single tabulated cdf).
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # proposition: pooled t-statistic
    lk.proposition(
        r"""
        If $X_1, \dots, X_n \sim \mathcal{N}(\mu_X, \sigma^2)$ iid and $Y_1, \dots, Y_m \sim \mathcal{N}(\mu_Y, \sigma^2)$ iid are independent samples with unknown but equal variance $\sigma^2$, then

        $$
        T_{m,n} = \frac{(M_m^Y - M_n^X) - (\mu_Y - \mu_X)}{S_{m,n}\sqrt{\dfrac{1}{n} + \dfrac{1}{m}}} \sim t_{n+m-2}
        $$

        is independent of $\mu_X, \mu_Y$ and $\sigma^2$, where

        $$
        S_{m,n}^2 = \frac{(n - 1)(S_n^X)^2 + (m - 1)(S_m^Y)^2}{n + m - 2}
        $$

        is the **pooled sample variance**.
        """,
        label="prop-pooled-t",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # consequence: pooled t-test
    lk.prose(
        r"""
        $\leadsto$ &nbsp; **pooled $t$-test** (applicable when $(S_n^X)^2 \approx (S_m^Y)^2$):

        $$
        T = \frac{M_m^Y - M_n^X}{S_{m,n}\sqrt{\dfrac{1}{n} + \dfrac{1}{m}}}, \qquad R_\alpha = \lbrace |t| \ge t_{n+m-2, 1-\alpha/2} \rbrace.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # example: apartments
    lk.example(
        r"""
        Let $X, Y$ be apartment prices (in 100 million KRW) in cities A and B. We test

        $$
        H_0 = \text{“}\mu_X = \mu_Y\text{”} \quad (\text{same average price}) \qquad \text{vs} \qquad H_1 = \text{“}\mu_X \neq \mu_Y\text{”}.
        $$

        Independent samples of sizes $n = 6$ and $m = 8$ give

        $$
        M_6^X = 4.5, \quad S_6^X = 0.52 \qquad \text{and} \qquad M_8^Y = 5.2, \quad S_8^Y = 0.60,
        $$

        whose sample standard deviations are similar in size. Computing the pooled variance and $t$-statistic:

        $$
        \begin{aligned}
        &\Longrightarrow \quad S_{8,6}^2 = \frac{5(0.52)^2 + 7(0.60)^2}{6 + 8 - 2} \approx 0.323 \quad \Longrightarrow \quad S_{8,6} \approx 0.568, \\[4pt]
        &\Longrightarrow \quad T \approx \frac{5.2 - 4.5}{0.568\sqrt{\frac{1}{6} + \frac{1}{8}}} \approx 2.28, \\[4pt]
        &\Longrightarrow \quad p = 2\Big(1 - \underbrace{P(T < 2.28; \mu_X = \mu_Y)}_{\mathclap{\text{cdf of } t_{12} \text{ (} 6 + 8 - 2 = 12 \text{ dof)}}}\Big) \approx 4.2\%.
        \end{aligned}
        $$

        $\leadsto$ &nbsp; much weaker evidence than in the thermometer example.
        """,
        title="Apartments",
    )
    return


@app.cell(hide_code=True)
def _(lk, thermometer_comparison_sketch):
    # module: independent samples
    # example: independent thermometers
    lk.example(
        [
            r"""
            Take the **same** thermometer data $(x_i, y_i)$ from Example 24.1, but ignore the pairing and treat $x_1, \dots, x_8$ and $y_1, \dots, y_8$ as independent samples:

            $$
            \begin{aligned}
            &M_8^X \approx 30.98, \quad S_8^X \approx 11.7, \qquad M_8^Y \approx 31.33, \quad S_8^Y \approx 11.7, \\[4pt]
            &\Longrightarrow \quad T = \frac{0.35}{11.7\sqrt{\frac{1}{8} + \frac{1}{8}}} \approx 0.06 \quad \Longrightarrow \quad p \approx 95\%.
            \end{aligned}
            $$

            No evidence at all!
            """,
            lk.figure(thermometer_comparison_sketch()),
        ],
        title="Thermometers Treated as Independent",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: independent samples
    # remark: why pairing matters
    lk.remark(
        r"""
        The pooled test ignores the pairing between $X_i$ and $Y_i$:

        $$
        \mathrm{SE}(M_n^Y - M_n^X) = S_{n,n}\sqrt{\frac{1}{n} + \frac{1}{n}} \approx 5.8, \qquad S_{n,n}^2 = \frac{(S_n^X)^2 + (S_n^Y)^2}{2}.
        $$

        The paired test combines $D_i = Y_i - X_i$ first, cancelling the large object-to-object temperature variation:

        $$
        \mathrm{SE}(M_n^D) = S_n^D\sqrt{\frac{1}{n}} \approx 0.063, \qquad (S_n^D)^2 = (S_n^X)^2 + (S_n^Y)^2 - 2S_n^{X,Y}.
        $$
        """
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
    # exercise: paired vs pooled
    lk.exercise(
        r"""
        Let $(X_1, Y_1), \dots, (X_5, Y_5) \sim f_{X,Y}$ iid, with data

        | $i$ | $1$ | $2$ | $3$ | $4$ | $5$ |
        |:--:|:--:|:--:|:--:|:--:|:--:|
        | $x_i$ | $92$ | $105$ | $88$ | $120$ | $97$ |
        | $y_i$ | $92$ | $107$ | $91$ | $124$ | $103$ |

        Let $H_0 = \text{“}\mu_X = \mu_Y\text{”}$, $H_1 = \text{“}\mu_X \neq \mu_Y\text{”}$, and $\alpha = 5\%$.

        a) Assume $D = Y - X \sim \mathcal{N}(\mu_D, \sigma_D^2)$. Test $H_0$ with the paired $t$-test, and find the p-value.

        b) Assume that the $x_i$ and the $y_i$ are independent samples from normal populations with equal variances. Test $H_0$ with the pooled $t$-test, and find the p-value.

        c) Show that $(S_n^D)^2 = (S_n^X)^2 + (S_n^Y)^2 - 2S_n^{X,Y}$, where $S_n^{X,Y} = \dfrac{1}{n-1}\sum_{i=1}^n (x_i - M_n^X)(y_i - M_n^Y)$, and compute $S_5^{X,Y}$.

        d) Compare the standard errors used in (a) and (b). Which of the two tests applies to these data?
        """,
        label="ex-paired-vs-pooled",
    )
    return


if __name__ == "__main__":
    app.run()
