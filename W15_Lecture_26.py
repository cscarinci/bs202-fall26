import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 26 · Least squares and model evaluation", css_file="lecturekit/style.css")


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
    lk.lecture(26, "Least squares and model evaluation")
    return


@app.cell(hide_code=True)
def _(Figure, lk, np):
    def rss_sketch():
        fig = Figure(figsize=(5.4, 3.2), layout="constrained")
        ax = fig.subplots()
        ax.axis("off")
        lk.arrow(ax, (-0.35, 0), (6.4, 0), "black", lw=1.0)
        lk.arrow(ax, (0, -0.35), (0, 4.1), "black", lw=1.0)
        ax.text(6.48, 0, "$x$", ha="left", va="center", fontsize=13)
        ax.text(0, 4.18, "$y$", ha="center", va="bottom", fontsize=13)

        xs = np.array([0.7, 1.35, 2.3, 3.1, 4.0, 5.0])
        ys = np.array([1.05, 3.15, 1.75, 2.6, 3.25, 1.45])
        a, b = 0.32, 0.52
        yhat = a * xs + b

        xl = np.linspace(-0.2, 5.7, 100)
        ax.plot(xl, a * xl + b, color=lk.BLUE, lw=2.0, zorder=3)
        for xi, yi, yhi in zip(xs, ys, yhat):
            ax.plot([xi, xi], [yi, yhi], color=lk.GREEN, lw=1.6, zorder=2)
        ax.plot(xs, yhat, "o", color=lk.BLUE, ms=4.2, zorder=4)
        ax.plot(xs, ys, "o", color=lk.RED, ms=5.2, zorder=5)

        i = 3
        ax.text(xs[i] - 0.12, ys[i] + 0.18, "$(x_i, y_i)$", color=lk.RED, fontsize=11, ha="right", va="bottom")
        ax.text(xs[i] + 0.12, 0.5 * (ys[i] + yhat[i]), r"$\varepsilon_i$", color=lk.GREEN, fontsize=12, ha="left", va="center")
        ax.text(xs[i] + 0.08, yhat[i] - 0.18, "$(x_i, h(x_i))$", color=lk.BLUE, fontsize=10.5, ha="left", va="top")
        ax.text(5.75, a * 5.7 + b, "$y = h(x) = ax + b$", color=lk.BLUE, fontsize=11.5, ha="left", va="center")

        ax.set_xlim(-0.5, 7.6)
        ax.set_ylim(-0.45, 4.4)
        return fig

    def bacterial_residual_sketch():
        fig = Figure(figsize=(7.2, 3.0), layout="constrained")
        ax1, ax2 = fig.subplots(1, 2)

        xi = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
        yi = xi**2
        ei = yi - (6.0 * xi - 7.0)
        xs = np.linspace(0.5, 5.5, 200)

        ax1.plot(xs, 6.0 * xs - 7.0, color=lk.BLUE, lw=1.8, label=r"$\hat{l}_5(x) = 6x - 7$")
        ax1.plot(xs, xs**2, color=lk.GREY, lw=1.2, ls="--", label=r"$y = x^2$")
        ax1.plot(xi, yi, "o", color=lk.RED, ms=5.5, zorder=5)
        ax1.legend(frameon=False, fontsize=9.5, loc="upper left")
        ax1.set_title(r"Data and best-fit line ($R^2 \approx 0.963$)", fontsize=10.5)
        ax1.set_xlabel("time $x$ (h)", fontsize=10.5)
        ax1.set_ylabel(r"area $y$ ($\mathrm{mm}^2$)", fontsize=10.5)
        ax1.set_xlim(0.4, 5.6)
        ax1.set_ylim(-3, 28)
        ax1.spines["top"].set_visible(False)
        ax1.spines["right"].set_visible(False)

        ax2.axhline(0.0, color=lk.BLUE, lw=1.8)
        ax2.plot(xs, xs**2 - 6.0 * xs + 7.0, color=lk.GREEN, lw=1.8)
        ax2.plot(xi, ei, "o", color=lk.RED, ms=5.5, zorder=5)
        ax2.text(3.0, -2.55, r"$\varepsilon = x^2 - 6x + 7$", color=lk.GREEN, fontsize=10.5, ha="center", va="top")
        ax2.text(5.35, 0.25, r"$\varepsilon = 0$", color=lk.BLUE, fontsize=10, ha="right", va="bottom")
        ax2.set_title("Residual plot", fontsize=10.5)
        ax2.set_xlabel("$x$", fontsize=10.5)
        ax2.set_ylabel(r"$\varepsilon$", fontsize=11, rotation=0, labelpad=8)
        ax2.set_xlim(0.4, 5.6)
        ax2.set_ylim(-3.5, 4.2)
        ax2.spines["top"].set_visible(False)
        ax2.spines["right"].set_visible(False)
        return fig

    return bacterial_residual_sketch, rss_sketch


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"""
        For jointly distributed random variables $(X, Y) \sim f_{X,Y}$:

        - $g(x) = E[Y \mid X = x]$ is the **best predictor** of $Y$ from $X = x$ (minimizes $\mathrm{MSE} = E[(Y - h(X))^2]$ among all functions $y = h(x)$).
        - $l(x) = \dfrac{\sigma_{X,Y}}{\sigma_X^2}(x - \mu_X) + \mu_Y$ is the **best linear predictor** (minimizes $\mathrm{MSE} = E[(Y - aX - b)^2]$ among all linear functions $y = ax + b$).

        > $\leadsto$ &nbsp; If $f_{X,Y}$ is known, we can calculate both $g(x)$ and $l(x)$.

        > $\leadsto$ &nbsp; If $f_{X,Y}$ is unknown, we must estimate them from data (much easier for $l(x)$).
        """,
        title="Last time",
        topic="Regression",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 11.3, 11.8")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # section
    lk.section("Least squares estimation")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # lead-in
    lk.prose(
        r"""
        Today we address two questions:

        - How do we **estimate** the best linear predictor from data?
        - How do we **evaluate** whether it is a good predictor?

        Given $(X_1, Y_1), \dots, (X_n, Y_n) \sim f_{X,Y}$ i.i.d. with unknown $f_{X,Y}$, we want estimators for the **linear regression coefficients**

        $$
        \alpha = \frac{\sigma_{X,Y}}{\sigma_X^2}, \qquad \beta = \mu_Y - \alpha\mu_X.
        $$

        $\leadsto$ &nbsp; We will find them by minimizing the **RSS** (residual sum of squares).
        """
    )
    return


@app.cell(hide_code=True)
def _(lk, rss_sketch):
    # module: least squares
    # definition: RSS statistic
    lk.definition(
        [
            r"""
            Given a line $y = h(x) = ax + b$, the **residual sum of squares (RSS)** statistic is defined as

            $$
            \mathrm{RSS}(a, b) = \sum_{i=1}^n \underbrace{(Y_i - aX_i - b)^2}_{\varepsilon_i^2},
            $$

            where $\varepsilon_i = Y_i - aX_i - b$ is the **residual error** of the line at data point $i$.
            """,
            lk.figure(rss_sketch()),
        ],
        label="def-rss",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # remark: sample MSE
    lk.remark(
        r"""
        The RSS is essentially the "sample MSE":

        $$
        \frac{1}{n}\sum_{i=1}^n (Y_i - aX_i - b)^2 = \text{sample mean of squared errors}.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # theorem: least squares estimators
    lk.theorem(
        r"""
        The statistics $\hat{\alpha}_n, \hat{\beta}_n$ minimizing $\mathrm{RSS}(a, b)$ are the **least squares estimators**

        $$
        \left\lbrace
        \begin{aligned}
        \hat{\alpha}_n &= \frac{\sum_{i=1}^n (X_i - M_n^X)(Y_i - M_n^Y)}{\sum_{i=1}^n (X_i - M_n^X)^2} = \frac{S_n^{X,Y}}{(S_n^X)^2}, \\[8pt]
        \hat{\beta}_n &= M_n^Y - \hat{\alpha}_n M_n^X = M_n^Y - \frac{S_n^{X,Y}}{(S_n^X)^2}\,M_n^X.
        \end{aligned}
        \right.
        $$

        $\Longrightarrow$ &nbsp; The **estimated line of best fit** is

        $$
        \hat{l}_n(x) = \hat{\alpha}_n x + \hat{\beta}_n = \frac{S_n^{X,Y}}{(S_n^X)^2}(x - M_n^X) + M_n^Y.
        $$
        """,
        title="Least Squares Estimators",
        label="thm-least-squares",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # proof
    lk.proof(
        r"""
        Using multivariable calculus again:

        $$
        \begin{aligned}
        \left\lbrace
        \begin{aligned}
        \frac{\partial}{\partial a}\,\mathrm{RSS}(a, b) &= 0 \\
        \frac{\partial}{\partial b}\,\mathrm{RSS}(a, b) &= 0
        \end{aligned}
        \right.
        &\Longleftrightarrow
        \left\lbrace
        \begin{aligned}
        \sum_{i=1}^n \varepsilon_i X_i &= 0 \\
        \sum_{i=1}^n \varepsilon_i &= 0
        \end{aligned}
        \right. && (\text{normal equations}) \\[8pt]
        &\Longleftrightarrow
        \left\lbrace
        \begin{aligned}
        a &= \frac{S_n^{X,Y}}{(S_n^X)^2} = \hat{\alpha}_n, \\[4pt]
        b &= M_n^Y - a M_n^X = \hat{\beta}_n.
        \end{aligned}
        \right.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # remark: MoM estimators
    lk.remark(
        r"""
        $\hat{\alpha}_n, \hat{\beta}_n$ are also the **method of moments (MoM) estimators** for $\alpha = \dfrac{\sigma_{X,Y}}{\sigma_X^2}$ and $\beta = \mu_Y - \alpha\mu_X$:

        $$
        \begin{aligned}
        \hat{\mu}_X^{\mathrm{MoM}} &= M_n^X, & \hat{\mu}_Y^{\mathrm{MoM}} &= M_n^Y, \\[4pt]
        (\hat{\sigma}_X^2)^{\mathrm{MoM}} &= \frac{n - 1}{n}(S_n^X)^2, & \hat{\sigma}_{X,Y}^{\mathrm{MoM}} &= \frac{n - 1}{n}S_n^{X,Y}.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # remark: sample correlation form
    lk.remark(
        r"""
        It is also useful to write $\hat{\alpha}_n$ and $\hat{\beta}_n$ in terms of the **sample correlation** $\rho_n^{X,Y} = \dfrac{S_n^{X,Y}}{S_n^X S_n^Y}$:

        $$
        \hat{\alpha}_n = \rho_n^{X,Y}\,\frac{S_n^Y}{S_n^X}, \qquad
        \hat{\beta}_n = M_n^Y - \rho_n^{X,Y}\,\frac{S_n^Y}{S_n^X}\,M_n^X.
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # example: hours of study vs quiz score
    lk.example(
        r"""
        | $x_i$ | $1$ | $2$ | $3$ | $4$ | $5$ |
        |:--:|:--:|:--:|:--:|:--:|:--:|
        | $y_i$ | $25$ | $55$ | $60$ | $65$ | $95$ |

        Sample summaries:

        $$
        \begin{aligned}
        M_5^X &= 3, & M_5^Y &= 60, \\
        (S_5^X)^2 &= \frac{1}{4}\cdot 10 = 2.5, & S_5^{X,Y} &= \frac{1}{4}\cdot 150 = 37.5, \\
        (S_5^Y)^2 &= \frac{1}{4}\cdot 2500 = 625, & \rho_5^{X,Y} &\approx 0.949.
        \end{aligned}
        $$

        $\Longrightarrow$ &nbsp; $\hat{\alpha}_5 = 15$, $\hat{\beta}_5 = 15$, so the estimated line of best fit is

        $$
        \hat{l}_5(x) = 15x + 15.
        $$
        """,
        title="Hours of Study vs. Quiz Score",
        label="ex-study-quiz",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: least squares
    # remark: interpretation and extrapolation
    lk.remark(
        r"""
        For each extra hour of study, the model predicts $15$ extra points.

        Already at $x = 6$, the prediction breaks down: $\hat{l}_5(6) = 105 > 100$ (the maximum score).
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # section
    lk.section(r"Model evaluation and $R^2$")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # lead-in
    lk.prose(
        r"""
        How good is our best linear predictor?

        - How much of the variability of $Y$ is explained by the line of best fit?
        - Is a line an appropriate model for the relation between $X$ and $Y$?
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # theorem: sum of squares decomposition
    lk.theorem(
        r"""
        Given $(X_1, Y_1), \dots, (X_n, Y_n) \sim f_{X,Y}$ i.i.d., let $\hat{Y}_i = \hat{l}_n(X_i) = \hat{\alpha}_n X_i + \hat{\beta}_n$. Then

        $$
        \mathrm{RSS} = \sum_{i=1}^n \underbrace{(Y_i - \hat{Y}_i)^2}_{\varepsilon_i^2} = \sum_{i=1}^n \underbrace{(Y_i - M_n^Y)^2}_{\delta_i^2} - \sum_{i=1}^n \underbrace{(\hat{Y}_i - M_n^Y)^2}_{\hat{\delta}_i^2},
        $$

        where $\varepsilon_i = Y_i - \hat{Y}_i$ is the **residual error**, $\delta_i = Y_i - M_n^Y$ is the **deviation from the mean**, and $\hat{\delta}_i = \hat{Y}_i - M_n^Y$ is the **predicted deviation**.
        """,
        label="thm-ss-decomp",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # proof
    lk.proof(
        r"""
        Since $\delta_i = \hat{\delta}_i + \varepsilon_i$,

        $$
        \begin{aligned}
        \delta_i^2 &= \hat{\delta}_i^2 + \varepsilon_i^2 + 2\hat{\delta}_i\varepsilon_i \\
        &= \hat{\delta}_i^2 + \varepsilon_i^2 + 2(\hat{\alpha}_n X_i + \hat{\beta}_n - M_n^Y)\varepsilon_i.
        \end{aligned}
        $$

        Summing over $i = 1, \dots, n$,

        $$
        \sum_{i=1}^n \delta_i^2 = \sum_{i=1}^n \hat{\delta}_i^2 + \sum_{i=1}^n \varepsilon_i^2 + 2\hat{\alpha}_n \underbrace{\sum_{i=1}^n X_i\varepsilon_i}_{=\,0} + 2(\hat{\beta}_n - M_n^Y)\underbrace{\sum_{i=1}^n \varepsilon_i}_{=\,0},
        $$

        where both cross terms vanish by the normal equations. Rearranging gives the identity.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # definition: TSS, RegSS, RSS, R^2
    lk.definition(
        r"""
        - **Total sum of squares** (total variability of $Y$ in the data):

        $$
        \mathrm{TSS} = \sum_{i=1}^n \delta_i^2 = \sum_{i=1}^n (Y_i - M_n^Y)^2 = (n - 1)(S_n^Y)^2.
        $$

        - **Regression sum of squares** (variability of $Y$ predicted by the model):

        $$
        \mathrm{RegSS} = \sum_{i=1}^n \hat{\delta}_i^2 = \sum_{i=1}^n (\hat{Y}_i - M_n^Y)^2.
        $$

        - **Residual sum of squares** (unexplained variability of $Y$):

        $$
        \mathrm{RSS} = \sum_{i=1}^n \varepsilon_i^2 = \sum_{i=1}^n (Y_i - \hat{Y}_i)^2.
        $$

        Thus $\mathrm{TSS} = \mathrm{RegSS} + \mathrm{RSS}$. If $\mathrm{TSS} \neq 0$, the **coefficient of determination** is

        $$
        R^2 = 1 - \frac{\mathrm{RSS}}{\mathrm{TSS}} = \frac{\mathrm{RegSS}}{\mathrm{TSS}} \in [0, 1],
        $$

        the fraction of the total variability of $Y$ explained by the linear model.

        > $\leadsto$ &nbsp; $R^2 = 1 \Longleftrightarrow \mathrm{RSS} = 0$ (collinear data).

        > $\leadsto$ &nbsp; $R^2 = 0 \Longleftrightarrow \mathrm{RegSS} = 0 \Longleftrightarrow \hat{Y}_i = M_n^Y \Longleftrightarrow \hat{\alpha}_n = 0$.
        """,
        label="def-r2",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # theorem: R^2 equals squared sample correlation
    lk.theorem(
        r"""
        $$
        R^2 = (\rho_n^{X,Y})^2, \qquad \text{where } \rho_n^{X,Y} = \frac{S_n^{X,Y}}{S_n^X S_n^Y} \text{ is the sample correlation.}
        $$
        """,
        label="thm-r2-corr",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # proof
    lk.proof(
        r"""
        $$
        \begin{aligned}
        R^2 = \frac{\mathrm{RegSS}}{\mathrm{TSS}} &= \frac{\sum_{i=1}^n (\hat{Y}_i - M_n^Y)^2}{\sum_{i=1}^n (Y_i - M_n^Y)^2} \\[6pt]
        &= \frac{\sum_{i=1}^n (\hat{\alpha}_n)^2 (X_i - M_n^X)^2}{\sum_{i=1}^n (Y_i - M_n^Y)^2} = \frac{(S_n^{X,Y})^2 (S_n^X)^2}{(S_n^X)^4 (S_n^Y)^2} = (\rho_n^{X,Y})^2.
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # takeaway
    lk.prose(r"$\Longrightarrow$ &nbsp; Sample correlation determines how much of the variation of $Y$ is predicted by the linear model!")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: r-squared
    # example: R^2 for study vs quiz score
    lk.example(
        r"""
        Returning to $\hat{l}_5(x) = 15x + 15$:

        | $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | sum of squares |
        |:--:|:--:|:--:|:--:|:--:|:--:|:--:|
        | $\hat{y}_i$ | $30$ | $45$ | $60$ | $75$ | $90$ | |
        | $\delta_i = y_i - M_5^Y$ | $-35$ | $-5$ | $0$ | $5$ | $35$ | $\mathrm{TSS} = 2500$ |
        | $\hat{\delta}_i = \hat{y}_i - M_5^Y$ | $-30$ | $-15$ | $0$ | $15$ | $30$ | $\mathrm{RegSS} = 2250$ |
        | $\varepsilon_i = y_i - \hat{y}_i$ | $-5$ | $10$ | $0$ | $-10$ | $5$ | $\mathrm{RSS} = 250$ |

        $$
        \Longrightarrow \quad R^2 = \frac{2250}{2500} = 0.9.
        $$

        $90\%$ of the score variability is explained by the model. *But is a linear model correct?*
        """,
        label="ex-study-r2",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: residual plots
    # section
    lk.section("Residual plots")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: residual plots
    # proposition: conditional mean of residuals
    lk.proposition(
        r"""
        Given $(X, Y) \sim f_{X,Y}$, let $\varepsilon = Y - l(X)$. Then

        $$
        E[\varepsilon \mid X = x] = g(x) - l(x).
        $$

        Therefore,

        $$
        g(x) = l(x) \quad \Longleftrightarrow \quad E[\varepsilon \mid X = x] = 0 \qquad \forall x.
        $$

        $\leadsto$ &nbsp; If the regression function is linear, the residual errors should be centered around $0$ throughout the range of $X$.
        """,
        label="prop-residual-mean",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: residual plots
    # definition: residual plot
    lk.definition(
        r"""
        Given observed data $(X_i, Y_i) = (x_i, y_i)$, the **residual plot** for the line of best fit $y = \hat{l}_n(x)$ is the set of points

        $$
        (x_i, \varepsilon_i), \qquad \varepsilon_i = y_i - \hat{l}_n(x_i).
        $$
        """,
        label="def-residual-plot",
    )
    return


@app.cell(hide_code=True)
def _(bacterial_residual_sketch, lk):
    # module: residual plots
    # example: bacterial colony
    lk.example(
        [
            r"""
            | time $x_i$ (h) | $1$ | $2$ | $3$ | $4$ | $5$ |
            |:--:|:--:|:--:|:--:|:--:|:--:|
            | colony area $y_i$ ($\mathrm{mm}^2$) | $1$ | $4$ | $9$ | $16$ | $25$ |
            | $\varepsilon_i$ | $2$ | $-1$ | $-2$ | $-1$ | $2$ |

            Here $\hat{l}_5(x) = 6x - 7$, with $\mathrm{TSS} = 374$ and $\mathrm{RSS} = 14$, giving

            $$
            R^2 = 1 - \frac{14}{374} \approx 0.963.
            $$

            Yet the residual plot reveals a clear parabolic pattern $\varepsilon = x^2 - 6x + 7$ around the horizontal line $\varepsilon = 0$ (which is always the line of best fit for a residual plot, by the normal equations).
            """,
            lk.figure(bacterial_residual_sketch()),
            r"$\therefore$ &nbsp; **A high value of $R^2$ does not establish linearity!**",
        ],
        title="Bacterial Colony",
        label="ex-bacterial-colony",
    )
    return


if __name__ == "__main__":
    app.run()
