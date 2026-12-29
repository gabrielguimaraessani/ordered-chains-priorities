# Rational identification and height selection for ordered difference chains

**Preprint · Version 1.0.1 · 29 December 2026**

**Author:** Gabriel Magalhães Nunes Guimarães · **ORCID:** [0000-0001-6289-2233](https://orcid.org/0000-0001-6289-2233) · **Version:** 1.0.1 · **License:** [CC-BY-4.0](LICENSE)

**Repository:** [https://github.com/gabrielguimaraessani/ordered-chains-priorities](https://github.com/gabrielguimaraessani/ordered-chains-priorities)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25748995.svg)](https://doi.org/10.5281/zenodo.25748995)

This version (v1.0.1) is archived on Zenodo. Version DOI: [10.5281/zenodo.25748995](https://doi.org/10.5281/zenodo.25748995). Concept DOI (all versions): [10.5281/zenodo.25728778](https://doi.org/10.5281/zenodo.25728778). Zenodo record: https://zenodo.org/records/25748995. Previous version (v1.0.0) remains preserved; its DOI: [10.5281/zenodo.25728779](https://doi.org/10.5281/zenodo.25728779). Previous Zenodo record: https://zenodo.org/records/25728779

Version 1.0.1 corrects the height normalization used for the uniform count of rational points on large-degree curves. See [CORRIGENDUM.md](CORRIGENDUM.md) and [CHANGELOG.md](CHANGELOG.md). The mathematical content of the rational-identification note and the stated selection exponents are unchanged.

This preprint contains two notes, which are proposed arguments, prepared with AI assistance. They have not undergone external peer review. No claim of historical priority is intended. The inherited background is retained separately under `background/`, including the unpublished supporting manuscript `background/degree-48.pdf` (*The First Moving Competitor for Ordered Difference Chains*), which is included unchanged for self-contained verification and is not itself a published preprint.

## What changed

1. **Every depth, at the dimension count.** Start with [the seven-page note](descent/rational-identification.pdf) or its [complete Markdown source](descent/DESCENT.md). The proposed induction excludes every nonidentity geometric deck transformation over the first $3k+1$ observations. It would give identification over a number field outside a thin subset of generating tuples. It needs no exact count of the geometric solutions in depth four or higher. The proof uses endpoint paths, variation of a six-term elliptic curve, a chart with rational polarized coordinates and two successive specializations. [POLES.md](descent/POLES.md) gives the argument at infinity using an alternative tridiagonal model for the same quotient.
2. **Nine terms at depth three.** Read [the four-page brief](pairgeo/nine-term-selection.pdf) and [the minimum-height rule](pairgeo/SELECTION.md). The proposed result is density-one recovery by a specified minimization rule, even though other rational explanations of much greater height might exist. The full argument uses [the determinant on a surface](pairgeo/SURFACE.md) together with [the residual curve and thin-set estimates](newheight/curves.md). It relies on the earlier geometric results for the nine-term curve. The stronger claims about [predicted tenth values](pairgeo/PREDICTION.md) and [factor degrees](pairgeo/SUBSETS.md) use extra inputs listed there. The figure plots theoretical exponents.
3. **Degree 278 and monodromy.** [The new check](check278/CHECK.md) verifies 834 simple geometric points across three different ten-entry prefixes at the second prime. The six-by-six derivative test holds the observations fixed. This differs from differentiating the ten-parameter forward map. The witness generator from the earlier project used FLINT. The new verifier uses the Python standard library alone. The separate [rank](check278/NUMRANK.md) and [boundary](check278/BOUNDARY.md) arguments were replayed. All three implementations are internal.

## What is still open

* Nine-term recovery **without** a choice of height objective, competitor cutoff or other restriction. The size of the set of generating tuples with any other rational explanation is not settled. A density estimate for bounded competitors does not prove unrestricted thinness.
* The minimum number of observations for Hilbert-generic uniqueness for $k\ge3$. The induction establishes a proposed upper bound only. It says nothing about other operator families.
* The exact degree in depth four, full monodromy in arbitrary depth and effective constants for the density estimates.
* The rank of the specialized Jacobian in exceptional cases. [The infinitesimal audit](audit/AUDIT.md) includes 86,670 residue checks, an independent treatment of cusps and the scope of a recent specialization result. [The conditional note](newheight/mordell.md) keeps an unrestricted height assertion separate from its fixed-cutoff consequence. Neither is required for the proposed induction.

## How to reproduce the computations

The recorded environment used CPython 3.12.16 on a little-endian 64-bit host. Use assertions. From the root of this extracted package, in a fresh environment, run

    python -m pip install -r requirements.txt
    python -B verify.py
    python -B verify.py --full

The first invocation checks the elliptic and seven-term examples, symbolic and finite-depth identities and the three alternative fibres. The full invocation also replays the NumPy rank computation with all four original prefixes, the integer boundary verifier, both residue tests and the period contraction. It extracts the prior rank package to a temporary directory. [verification.log](verification.log) records the full run before sealing this preprint. With the manifest present the driver also checks internal SHA-256 digests. The numerical tests verify finite claims, not all steps of the proofs.

For the three alternative fibres alone, with no third-party dependencies, run

    python -ISB check278/residual.py

The shell search in the nine-term note is an algorithmic specification. This preprint does not claim a production nine-observation solver or a run-time benchmark. The chart identities and exact finite-field checks have runnable code.

## PDF and figure sources

The included PDFs are ready to read. To regenerate the first from Markdown use Pandoc 3.1.11.1 and the included Python Typst version, then run the following in the descent directory.

    python render.py

The resulting Typst source can also be compiled directly. From the package root regenerate the other figure and brief with

    python pairgeo/plot.py
    python -c "import typst; typst.compile('pairgeo/nine-term-selection.typ', output='pairgeo/nine-term-selection.pdf')"

## Earlier research inputs

The background directory includes the published v1.0.0 manuscript [background/one-more-term.pdf](background/one-more-term.pdf), *One more term identifies an ordered chain of rational differences* ([GitHub](https://github.com/gabrielguimaraessani/one-more-term); Zenodo version DOI [10.5281/zenodo.25688384](https://doi.org/10.5281/zenodo.25688384), concept DOI [10.5281/zenodo.25688383](https://doi.org/10.5281/zenodo.25688383)); the unpublished degree-48 manuscript [background/degree-48.pdf](background/degree-48.pdf), *The First Moving Competitor for Ordered Difference Chains*, kept unchanged as supporting background for self-contained verification; the previous shift bound; and the marked-height argument. The published v1.0.0 archive [background/rank-57.zip](background/rank-57.zip), *The generic Mordell–Weil group of an ordered difference chain* ([GitHub](https://github.com/gabrielguimaraessani/rank-57); Zenodo version DOI [10.5281/zenodo.25727710](https://doi.org/10.5281/zenodo.25727710), concept DOI [10.5281/zenodo.25727709](https://doi.org/10.5281/zenodo.25727709)), contains its original dependencies, including the v1.0.0 archives of *Arithmetic Identifiability of Ordered Rational Difference Chains* ([GitHub](https://github.com/gabrielguimaraessani/sequence-arithmetic); Zenodo version DOI [10.5281/zenodo.25724338](https://doi.org/10.5281/zenodo.25724338), concept DOI [10.5281/zenodo.25724337](https://doi.org/10.5281/zenodo.25724337)) and *Gonality, Rigidity and Rational Points for Ordered Difference Chains* ([GitHub](https://github.com/gabrielguimaraessani/nine-term-rigidity); Zenodo version DOI [10.5281/zenodo.25724452](https://doi.org/10.5281/zenodo.25724452), concept DOI [10.5281/zenodo.25724451](https://doi.org/10.5281/zenodo.25724451)) under its background directory. Those archival files describe their own stages of the investigation. The status in the present README applies to this preprint. External sources are linked at the steps using them in the technical notes.

## Citation and license

Citation metadata are in [CITATION.cff](CITATION.cff) and [CITATION.bib](CITATION.bib). The preprint, notes, code and data are licensed under [CC-BY-4.0](LICENSE).
