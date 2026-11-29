import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="BS202 · Lecture 4 · Random variables", css_file="lecturekit/style.css")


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
    lk.lecture(4, "Random variables")
    return


@app.cell(hide_code=True)
def _(Figure):
    # Helpers of this lecture: bare sketches

    def blank(w, h, xlim, ylim):
        """A figure with one bare axis (no frame) for sketches."""
        fig = Figure(figsize=(w, h), layout="constrained")
        ax = fig.subplots()
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_aspect("equal")
        ax.axis("off")
        return fig, ax

    return (blank,)


@app.cell(hide_code=True)
def _(blank, lk):
    # module: recap
    # recap: conditional probability, independence, Bayes' rule, with the sketch of S split into B_1, B_2, B_3 and A across them
    _fig, _ax = blank(3.2, 1.9, (-0.25, 3.15), (-0.1, 1.55))
    _ax.fill([0.3, 2.7, 2.7, 0.3], [0.35, 0.35, 0.95, 0.95], color=lk.LIGHT, lw=0)
    _ax.plot([0, 3, 3, 0, 0], [0, 0, 1.3, 1.3, 0], color="black", lw=1.0)
    for _x in (1, 2):
        _ax.plot([_x, _x], [0, 1.3], color="black", lw=1.0)
    _ax.plot([0.3, 2.7, 2.7, 0.3, 0.3], [0.35, 0.35, 0.95, 0.95, 0.35], color=lk.BLUE, lw=1.4)
    for _k, _x in enumerate((0.65, 1.5, 2.35)):
        _ax.text(_x, 0.65, rf"$A \cap B_{_k + 1}$", fontsize=12, ha="center", va="center")
        _ax.text(_k + 0.5, 0.16, rf"$B_{_k + 1}$", fontsize=12, ha="center", va="center")
    _ax.text(2.72, 1.0, "$A$", color=lk.BLUE, fontsize=13, ha="left", va="bottom")
    _ax.text(-0.06, 1.34, "$S$", fontsize=13, ha="right", va="bottom")

    lk.recap(
        r"$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ &nbsp; (probability of $A$ given $B$, i.e. $P(A \cap B)$ relative to $P(B)$)",
        r"> $\leadsto$ &nbsp; $P(A \cap B) = P(A \mid B) \, P(B)$",
        r"If knowing $B$ does not change our belief in $A$, then $A$ and $B$ are **independent**:",
        r"> $\leadsto$ &nbsp; $P(A \mid B) = P(A) \iff P(A \cap B) = P(A) \, P(B)$",
        lk.gap(),
        r"Bayes' rule: &nbsp; $P(B \mid A) = \dfrac{P(A \cap B)}{P(A)} = \dfrac{P(A \mid B) \, P(B)}{P(A \mid B) \, P(B) + P(A \mid B^c) \, P(B^c)}$",
        r"$\leadsto$ &nbsp; more generally: &nbsp; $P(B_j \mid A) = \dfrac{P(A \cap B_j)}{P(A)} = \dfrac{P(A \mid B_j) \, P(B_j)}{\sum_{i=1}^{k} P(A \mid B_i) \, P(B_i)}$",
        lk.figure(_fig),
        r"$B_1 \cup B_2 \cup \dots \cup B_k = S$ (exhaustive), &nbsp; $B_i \cap B_j = \emptyset \ \ \forall \, i \neq j$ (mutually disjoint)",
        lk.rows(
            [
                (r"$P(B_i)$ = prior level of belief", r"(disease prevalence before testing)"),
                (r"$P(B_i \mid A)$ = posterior level of belief", r"(probability of disease after testing)"),
                (r"$P(A \mid B_i)$ = likelihoods", r"(true positive and false positive rates)"),
            ],
            indent=1,
        ),
        r"Law of total probability: &nbsp; $P(A) = \displaystyle\sum_{i=1}^{k} P(A \mid B_i) \, P(B_i)$.",
        title="Last time",
        topic="Knowledge about an event can change our belief about other events",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("WMS 2.11, 3.1")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: random variables
    # section
    lk.section("Random variables")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: random variables
    # motivation: measurements instead of the full probability space
    lk.prose(
        r"""
        random experiment &nbsp; $\leftrightsquigarrow$ &nbsp; probability space $(S, \mathcal{E}, P)$

        > $\leadsto$ &nbsp; so far we considered “simple” examples: equally likely outcomes, finite sets, counting

        > $\leadsto$ &nbsp; in general, $(S, \mathcal{E}, P)$ is too complicated: no direct description, messy algebra of events, hard to compute probability
        """,
        lk.gap(),
        r"""
        measurements on random experiments &nbsp; $\leftrightsquigarrow$ &nbsp; real-valued functions on the sample space

        > $\leadsto$ &nbsp; assign real numbers to each outcome

        > $\leadsto$ &nbsp; simplify the model by focusing on those numbers only
        """,
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: random variables
    # definition: random variable and state space
    lk.definition(
        r"""
        Given a probability space $(S, \mathcal{E}, P)$, a **random variable** on $S$ is a function

        $$
        X : S \longrightarrow \mathbb{R}, \qquad o \longmapsto X(o).
        $$

        The image of $X$,

        $$
        S_X = \mathrm{Im}(X) = \{ x \in \mathbb{R} \mid X(o) = x \text{ for some } o \in S \} \subseteq \mathbb{R},
        $$

        is called the **state space** of $X$.
        """,
        label="def-rv",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: random variables
    # consequence: state space as simpler sample space
    lk.prose(r"$\leadsto$ &nbsp; the state space $S_X$ is a simpler version of the sample space $S$.")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: random variables
    # example: a DGIST student at random
    lk.example(
        r"""
        Choose a current DGIST student at random.

        $S = \{ \text{3000 individual human beings} \}$

        > $\leadsto$ &nbsp; how can we describe events?

        > > $A = \{\text{male}\}$, $B = \{\text{female}\}$, $C = \{\text{non-binary}\}$, $D = \{\text{Korean}\}$, $E = \{\text{plays football}\}$, …

        > $\leadsto$ &nbsp; there is a huge number of events; it is hopeless to build a “complete” model

        > $\leadsto$ &nbsp; instead, collect measurements of interest and model those measurements only:

        $X$ = entry year at DGIST &nbsp; $\leadsto$ &nbsp; $S_X = \{2018, 2019, \dots, 2026\}$

        $Y$ = current GPA &nbsp;&nbsp; $\leadsto$ &nbsp; $S_Y \subseteq [0, 4]$
        """,
        label="ex-dgist",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: distribution
    # section
    lk.section("Induced probability distribution")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: distribution
    # remark: state space, algebra and distribution of X as simpler versions of S, E and P
    lk.remark(
        [
            r"Given $X : S \longrightarrow \mathbb{R}$:",
            r"> **state space** $S_X = \mathrm{Im}(X) \subseteq \mathbb{R}$: simpler version of $S$.",
            r"> **algebra of subsets** $\mathcal{E}_X$ of $\mathbb{R}$: simpler version of $\mathcal{E}$, consisting of relevant subsets in $\mathbb{R}$ such as points and intervals.",
            r"> **probability distribution** of $X$, $P_X : \mathcal{E}_X \longrightarrow [0, 1]$: simpler version of $P$, given by",
            r"$$ P_X(A) = P(\{ o \in S \mid X(o) \in A \}) = P(X \in A), $$",
            r"> > the probability of the outcomes whose value of $X$ belongs to $A$.",
        ]
    )
    return


@app.cell(hide_code=True)
def _(blank, lk):
    # module: distribution
    # example: the entry year at DGIST, with the sketch of y = P_X({x})
    _fig, _ax = blank(5.6, 2.6, (-1.0, 18.4), (-2.3, 6.6))
    lk.arrow(_ax, (-0.5, 0), (17.8, 0), "black", lw=0.9)
    lk.arrow(_ax, (0, -0.4), (0, 6.4), "black", lw=0.9)
    _vals = [0, 0, 0, 0, 0, 0, 0, 0.3, 0.6, 1.5, 2.6, 3.6, 4.3, 4.9, 5.2, 5.6]
    for _k, _v in enumerate(_vals):
        _ax.plot([_k + 1, _k + 1], [-0.1, 0.1], color="black", lw=0.9)
        _ax.plot(_k + 1, _v, "o", color=lk.BLUE, ms=4, zorder=4)
        if _k % 3 == 0:  # full years, every third one
            _ax.text(_k + 1, -0.3, f"${2011 + _k}$", fontsize=12, ha="center", va="top")
    _ax.text(17.9, -0.3, "$x$", fontsize=13, ha="center", va="top")
    _ax.text(0.35, 6.3, "$y$", fontsize=13, ha="left", va="top")
    _ax.text(11.5, 4.4, r"$y = P_X(\{x\})$", color=lk.BLUE, fontsize=13, ha="right", va="center")
    _ax.plot([0.7, 0.7, 7.3, 7.3], [-1.15, -1.4, -1.4, -1.15], color=lk.GREY, lw=1.0)
    _ax.text(4, -1.55, r"graduated ($x \notin S_X$)", fontsize=11, ha="center", va="top")

    lk.example(
        [
            r"""
            $S = \{ \text{all current DGIST students} \}$

            $X$ = entry year at DGIST &nbsp; $\leadsto$ &nbsp; $S_X = \{2018, \dots, 2025, 2026\}$

            $$
            \underbrace{P_X(\{2026\})}_{\substack{\scriptstyle \{2026\} \subseteq \mathbb{R} \\ \scriptstyle \text{easy to characterize} \\ \scriptstyle \text{from a DGIST census}}}
            \quad = \quad
            \underbrace{P(\{\text{is freshman}\})}_{\substack{\scriptstyle \text{subset of humans} \\ \scriptstyle \text{impossible to model} \\ \scriptstyle \text{completely}}}
            \quad = \quad P(X = 2026) \rule[-3.2em]{0pt}{0pt}
            $$
            """,
            lk.figure(_fig),
            r"In probability theory, we focus on modeling random variables and their distributions rather than the full underlying probability spaces.",
        ],
        label="ex-year",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: distribution
    # definition: discrete and continuous random variables
    lk.definition(
        [
            r"A random variable $X : S \longrightarrow \mathbb{R}$ is called",
            r"> • &nbsp; **discrete** if $S_X = \mathrm{Im}(X)$ consists of *countably many* points;",
            r"> • &nbsp; **continuous** if $S_X = \mathrm{Im}(X)$ is uncountable + extra conditions (later).",
        ],
        label="def-discrete-continuous",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: distribution
    # remark: countable sets
    lk.remark(r"A set is *countable* when we can list its elements as 1st, 2nd, 3rd, …")
    return



@app.cell(hide_code=True)
def _(lk):
    # module: distribution
    # example: two dice, largest face and sum of faces
    lk.example(
        r"""
        > $\leadsto$ &nbsp; $S = \{ (i, j) \mid i, j \in \{1, 2, 3, 4\} \}$

        $X(i, j) = \max(i, j) = \text{largest face} \quad \leadsto \quad S_X = \{1, 2, 3, 4\}$

        $Y(i, j) = i + j = \text{sum of faces} \quad \leadsto \quad S_Y = \{2, 3, \dots, 7, 8\}$
        """,
        title="Rolling Two Fair 4-Sided Dice",
        label="ex-dice",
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
    # exercise: contaminated kits
    lk.exercise(
        r"""
        A lab uses chemical kits from three suppliers.

        > $P(S_1) = 50\%$, $P(S_2) = 30\%$, $P(S_3) = 20\%$

        Contamination rate of kits from each supplier is

        > $P(C \mid S_1) = 1\%$, $P(C \mid S_2) = 2\%$, $P(C \mid S_3) = 5\%$

        a) What is the probability that a kit is contaminated?

        b) Given a contaminated kit, what is the probability it came from supplier 3?
        """,
        label="ex-practice-1",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: practice
    # exercise: balls without replacement
    lk.exercise(
        r"""
        A box has 5 red, 4 blue and 3 green balls.

        Choose 3 without replacement. Find the probability that no ball is red.
        """,
        label="ex-practice-2",
    )
    return


if __name__ == "__main__":
    app.run()
