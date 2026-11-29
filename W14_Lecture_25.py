import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 25 · Linear regression", css_file="lecturekit/style.css")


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
    lk.lecture(25, "Linear regression")
    return


@app.cell(hide_code=True)
def _(Figure, lk, np):
    def three_predictors_sketch():
        fig = Figure(figsize=(5.4, 3.3), layout="constrained")
        ax = fig.subplots()
        ax.axis("off")
        lk.arrow(ax, (-0.35, 0), (2.75, 0), "black", lw=1.0)
        lk.arrow(ax, (0, -0.4), (0, 5.1), "black", lw=1.0)
        ax.text(2.8, 0, "$x$", ha="left", va="center", fontsize=13)
        ax.text(0, 5.15, "$y$", ha="center", va="bottom", fontsize=13)

        x = np.linspace(-0.2, 2.25, 250)
        ax.plot(x, np.full_like(x, 2.0), color=lk.GREEN, lw=1.8)
        ax.plot(x, 2.0 * x, color=lk.BLUE, lw=1.8)
        ax.plot(x, x**2, color=lk.RED, lw=1.8)

        pts_x = [0, 1, 2]
        pts_y = [0, 1, 4]
        ax.plot(pts_x, pts_y, "o", color="black", ms=5.5, zorder=5)
        ax.text(1.06, 0.85, "$(1, 1)$", fontsize=10.5, ha="left", va="top")
        ax.text(1.88, 4.05, "$(2, 4)$", fontsize=10.5, ha="right", va="bottom")

        ax.text(2.28, 2.0, "$y = h_1(x) = 2$", color=lk.GREEN, fontsize=11.5, ha="left", va="center")
        ax.text(2.12, 4.15, "$y = h_2(x) = 2x$", color=lk.BLUE, fontsize=11.5, ha="left", va="center")
        ax.text(2.22, 4.88, "$y = h_3(x) = x^2$", color=lk.RED, fontsize=11.5, ha="left", va="center")

        ax.set_xlim(-0.45, 3.45)
        ax.set_ylim(-0.5, 5.4)
        return fig

    DATA_X = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
    DATA_Y = np.array([1.5, 3.1, 2.6, 5.2, 4.4, 5.5, 7.0, 6.7])
    _MX = float(DATA_X.mean())
    _MY = float(DATA_Y.mean())
    A_OPT = float(np.mean((DATA_X - _MX) * (DATA_Y - _MY)) / np.mean((DATA_X - _MX) ** 2))
    B_OPT = _MY - A_OPT * _MX
    MSE_OPT = float(np.mean((DATA_Y - (A_OPT * DATA_X + B_OPT)) ** 2))

    def least_squares_sketch(a, b):
        fig = Figure(figsize=(6.4, 3.2), layout="constrained")
        ax = fig.subplots()
        xs = np.linspace(0.4, 8.6, 200)
        yhat = a * DATA_X + b
        mse = float(np.mean((DATA_Y - yhat) ** 2))

        ax.plot(xs, A_OPT * xs + B_OPT, color=lk.GREY, lw=1.4, ls=(0, (4, 3)), label="best fit")
        ax.plot(xs, a * xs + b, color=lk.RED, lw=2.0, label=r"$y = ax + b$")
        for xi, yi, yhi in zip(DATA_X, DATA_Y, yhat):
            ax.plot([xi, xi], [yi, yhi], color=lk.GREEN, lw=1.6, zorder=3)
        ax.plot(DATA_X, yhat, "o", color=lk.BLUE, ms=4.2, zorder=4)
        ax.plot(DATA_X, DATA_Y, "o", color="black", ms=5.5, zorder=5)

        ax.text(8.5, A_OPT * 8.5 + B_OPT - 0.55, "least squares", color=lk.GREY, fontsize=10.5, ha="right", va="top")
        ax.set_xlabel("$x$", fontsize=11.5)
        ax.set_ylabel("$y$", fontsize=11.5, rotation=0, labelpad=10)
        ax.set_xlim(0.3, 8.8)
        ax.set_ylim(0.0, 8.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        return fig, mse

    return A_OPT, B_OPT, MSE_OPT, least_squares_sketch, three_predictors_sketch


@app.cell(hide_code=True)
def _(lk):
    # Controls of the interactive least-squares figure.
    ls_a = lk.slider(0.0, 1.5, step=0.05, value=0.75, label="$a$")
    ls_b = lk.slider(-1.0, 3.5, step=0.1, value=1.1, label="$b$")
    return ls_a, ls_b


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"""
        Given random variables $X, Y$, is $\mu_X = \mu_Y$?

        > $\leadsto$ &nbsp; **paired samples** (joint) vs **independent samples**.
        """,
        title="Last time",
        topic="Two-sample hypothesis testing",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 5.11, 11.1-11.3")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # section
    lk.section("Predictors and mean squared error")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # lead-in
    lk.prose(
        r"Suppose $X$ and $Y$ are measured on the same experiment (so they have a joint distribution). Can we predict $Y$ from $X$?"
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # example: input-output pairs
    lk.example(
        r"""
        - $X =$ temperature, &nbsp; $Y =$ ice cream sales
        - $X =$ hours of sleep (or hours of study), &nbsp; $Y =$ score on the final exam

        $\leadsto$ &nbsp; $X$ is the measured input, $Y$ is the predicted output.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # remark: Y does not need to be a function of X
    lk.remark(r"$Y$ does not need to be a function of $X$: we only assume $X$ and $Y$ are not independent!")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # definition: predictor
    lk.definition(
        r"""
        Given random variables $X$ and $Y$, a **predictor** of $Y$ from $X$ is a random variable

        $$
        \hat{Y} = h(X)
        $$

        defined by a function $h : \mathbb{R} \longrightarrow \mathbb{R}$.
        """,
        label="def-predictor",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: predictors
    # definition: mean squared error
    lk.definition(
        r"""
        The **mean squared error** of a predictor $\hat{Y} = h(X)$ is

        $$
        \mathrm{MSE}(h) = E\big[(Y - h(X))^2\big],
        $$

        the average of the square of the prediction error.
        """,
        label="def-mse",
    )
    return


@app.cell(hide_code=True)
def _(lk, three_predictors_sketch):
    # module: predictors
    # example: three predictors on three points
    lk.example(
        [
            r"""
            Let $(X, Y) \sim f_{X,Y}$ be uniform on $\lbrace (0, 0), (1, 1), (2, 4) \rbrace$, so $f_{X,Y}(0, 0) = f_{X,Y}(1, 1) = f_{X,Y}(2, 4) = \dfrac{1}{3}$.

            $$
            \begin{array}{ll}
            h_1(x) = 2 & \leadsto \quad \mathrm{MSE}(h_1) = (0 - 2)^2\tfrac{1}{3} + (1 - 2)^2\tfrac{1}{3} + (4 - 2)^2\tfrac{1}{3} = 3, \\[4pt]
            h_2(x) = 2x & \leadsto \quad \mathrm{MSE}(h_2) = (0 - 0)^2\tfrac{1}{3} + (1 - 2)^2\tfrac{1}{3} + (4 - 4)^2\tfrac{1}{3} = \tfrac{1}{3}, \\[4pt]
            h_3(x) = x^2 & \leadsto \quad \mathrm{MSE}(h_3) = (0 - 0)^2\tfrac{1}{3} + (1 - 1)^2\tfrac{1}{3} + (4 - 4)^2\tfrac{1}{3} = 0.
            \end{array}
            $$
            """,
            lk.figure(three_predictors_sketch()),
        ],
        title="Comparing Predictors",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: regression function
    # section
    lk.section("The regression function")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: regression function
    # theorem: conditional expectation minimizes MSE
    lk.theorem(
        r"""
        Among all predictors $\hat{Y} = h(X)$, the smallest mean squared error is achieved by the **regression function**

        $$
        g(x) = E[Y \mid X = x].
        $$
        """,
        label="thm-regression-function",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: regression function
    # example: customer arrival times
    lk.example(
        r"""
        Let $X$ be the arrival time of the 1st customer and $Y$ the arrival time of the 2nd customer, assuming independent waiting times $X \sim \mathrm{Exp}(\lambda)$ and $Y - X \sim \mathrm{Exp}(\lambda)$ ($\lambda =$ average number of customers per unit of time).

        Then $f_{X,Y}(x, y) = \lambda^2 e^{-\lambda y}$ for $0 < x < y$, so

        $$
        \begin{aligned}
        &f_X(x) = \int_x^{+\infty} \lambda^2 e^{-\lambda y}\,dy = \lambda e^{-\lambda x}, && (x > 0) \\[4pt]
        &f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)} = \frac{\lambda^2 e^{-\lambda y}}{\lambda e^{-\lambda x}} = \lambda e^{-\lambda(y - x)}. && (y > x)
        \end{aligned}
        $$

        The regression function is

        $$
        \begin{aligned}
        E[Y \mid X = x] &= \int_x^{+\infty} y\,f_{Y \mid X}(y \mid x)\,dy = \int_x^{+\infty} y\,\lambda e^{-\lambda(y - x)}\,dy \\[4pt]
        &= \int_0^{+\infty} (x + z)\,\lambda e^{-\lambda z}\,dz = x + \underbrace{\frac{1}{\lambda}}_{\mathclap{\text{avg. waiting time}}}.
        \end{aligned}
        $$

        $\Longrightarrow$ &nbsp; if the 1st customer arrives at $x$, your best prediction for the 2nd customer's arrival time is $x + \dfrac{1}{\lambda}$, so $\hat{Y} = X + \dfrac{1}{\lambda}$.
        """,
        title="Customer Arrival Times",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear regression
    # section
    lk.section("Linear regression")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear regression
    # lead-in
    lk.prose(
        r"""
        When the joint distribution of $(X, Y)$ is unknown, it is usually hard to estimate the full regression function $\hat{Y}^{\mathrm{MSE}} = E[Y \mid X]$ from data.

        It becomes much easier if we restrict $h$ to a specific family of functions (constant, linear, quadratic, ...). **Linear regression** finds the best linear predictor of $Y$ from $X$.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear regression
    # theorem: best linear predictor
    lk.theorem(
        r"""
        Among all linear predictors $\hat{Y} = aX + b$ (with $\sigma_X^2 > 0$), the smallest mean squared error is achieved by

        $$
        a = \frac{\sigma_{X,Y}}{\sigma_X^2}, \qquad b = \mu_Y - a\mu_X.
        $$

        The **best linear predictor** is therefore

        $$
        \hat{Y} = \frac{\sigma_{X,Y}}{\sigma_X^2}(X - \mu_X) + \mu_Y.
        $$
        """,
        label="thm-best-linear-predictor",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: linear regression
    # proof
    lk.proof(
        r"""
        Expanding the mean squared error as a function of $(a, b)$,

        $$
        \begin{aligned}
        \mathrm{MSE}(a, b) &= E\big[(aX + b - Y)^2\big] \\
        &= a^2 E[X^2] + 2ab E[X] + b^2 - 2a E[XY] - 2b E[Y] + E[Y^2].
        \end{aligned}
        $$

        Setting the partial derivatives to zero gives

        $$
        \begin{aligned}
        \left\lbrace
        \begin{aligned}
        \frac{\partial}{\partial a}\,\mathrm{MSE}(a, b) &= 0 \\
        \frac{\partial}{\partial b}\,\mathrm{MSE}(a, b) &= 0
        \end{aligned}
        \right.
        &\Longleftrightarrow
        \left\lbrace
        \begin{aligned}
        2a E[X^2] + 2b E[X] - 2 E[XY] &= 0 \\
        2a E[X] + 2b - 2 E[Y] &= 0
        \end{aligned}
        \right. \\[6pt]
        &\Longleftrightarrow
        \left\lbrace
        \begin{aligned}
        a &= \frac{E[XY] - E[X]E[Y]}{E[X^2] - E[X]^2} = \frac{\sigma_{X,Y}}{\sigma_X^2}, \\
        b &= E[Y] - a E[X] = \mu_Y - a\mu_X.
        \end{aligned}
        \right.
        \end{aligned}
        $$

        Since the Hessian $\begin{bmatrix} 2E[X^2] & 2E[X] \\ 2E[X] & 2 \end{bmatrix}$ has positive trace and determinant $4\sigma_X^2 > 0$, this critical point is the unique global minimum.
        """
    )
    return


@app.cell(hide_code=True)
def _(A_OPT, B_OPT, MSE_OPT, least_squares_sketch, lk, ls_a, ls_b):
    # module: linear regression
    # least-squares line for data
    _fig, _mse = least_squares_sketch(ls_a.value, ls_b.value)
    lk.prose(
        r"""
        Given observed pairs $(x_1, y_1), \dots, (x_n, y_n)$, taking $(X, Y)$ uniform on the $n$ data points gives residuals $\varepsilon_i = y_i - \hat{y}_i = y_i - (ax_i + b)$ and

        $$
        \mathrm{MSE}(a, b) = \frac{\varepsilon_1^2 + \dots + \varepsilon_n^2}{n}.
        $$

        Thus $y = \dfrac{\sigma_{X,Y}}{\sigma_X^2}(x - \mu_X) + \mu_Y$ is the **least-squares line of best fit**:
        """,
        lk.interactive(
            _fig,
            controls=[ls_a, ls_b],
            readout=lk.table(
                [
                    (r"$\mathrm{MSE}(a, b)$", f"{_mse:.3f}"),
                    (r"$\mathrm{MSE}^*$", f"{MSE_OPT:.3f}"),
                    (r"best $(a^*, b^*)$", f"({A_OPT:.2f}, {B_OPT:.2f})"),
                ]
            ),
        ),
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
    # exercise: nonlinear vs linear
    lk.exercise(
        r"""
        Let $(X, Y)$ be uniform on the three points $(-1, 1)$, $(0, 0)$ and $(1, 1)$.

        a) Find the regression function $g(x) = E[Y \mid X = x]$ and $\mathrm{MSE}(g)$.

        b) Find $\sigma_{X,Y}$, the best linear predictor $\hat{Y} = aX + b$, and its $\mathrm{MSE}$. Compare with (a).
        """,
        label="ex-regression-three-points",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # exercise: least-squares line
    lk.exercise(
        r"""
        Let $(x_1, y_1), \dots, (x_4, y_4)$ be the data

        | $x_i$ | $2$ | $4$ | $6$ | $8$ |
        |:--:|:--:|:--:|:--:|:--:|
        | $y_i$ | $3$ | $4$ | $6$ | $9$ |

        and let $(X, Y)$ be uniform on the four points $(x_i, y_i)$.

        a) Let $e_i = y_i - (ax_i + b)$. Show that $\mathrm{MSE}(a, b) = \dfrac{1}{4}\sum_{i=1}^4 e_i^2$, and that at the minimum of $\mathrm{MSE}$, $\sum_{i=1}^4 e_i = 0$ and $\sum_{i=1}^4 x_i e_i = 0$.

        b) Solve the equations of (a) for $a$ and $b$, and find the $\mathrm{MSE}$. Draw the data and the line $y = ax + b$.

        c) Find the best linear predictor $\hat{x} = a'y + b'$ of $X$ from $Y$, and draw the line $x = a'y + b'$ in the same figure. Show that $aa' = \rho_{X,Y}^2$.
        """,
        label="ex-least-squares-four-points",
    )
    return


if __name__ == "__main__":
    app.run()
