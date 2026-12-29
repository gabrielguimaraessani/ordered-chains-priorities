# Rational identification and height selection for ordered difference chains · v1.0.1

**Release date:** 29 December 2026

### Changes in v1.0.1

This corrective release fixes a height-normalization error in Section 4 of `newheight/curves.md`. The separate-coordinate reading of the previous plane-curve bound is replaced by the projective-height theorem of Binyamini, Cluckers and Kato (arXiv:2401.03982, Theorem 1), applied to projective closures. The nine-term brief now cites this theorem. The stated density estimates and selection exponents are unchanged. The rational-identification note is reissued with updated version and date only. See CORRIGENDUM.md and CHANGELOG.md in the repository.

The original v1.0.0 tag, release and Zenodo record remain unchanged.

This preprint contains two notes on ordered chains of rational differences.

*Rational identification of ordered difference chains at every depth* proposes a proof that 3k+1 observations suffice for rational identification at every depth k, outside a thin set of generating tuples. The proposed induction excludes every nonidentity geometric deck transformation over the first 3k+1 observations. It needs no exact count of the geometric solutions in depth four or higher.

*Selecting an ordered chain from nine observations* proposes density-one recovery at depth three from nine observations by selecting the regular rational hypothesis of minimum height, even though other rational explanations of much greater height might exist.

This version corrects v1.0.0 ([10.5281/zenodo.25728779](https://doi.org/10.5281/zenodo.25728779)). The version DOI for v1.0.1 is pending. Concept DOI (all versions): [10.5281/zenodo.25728778](https://doi.org/10.5281/zenodo.25728778).

The release includes both English notes and their editable sources, the longer arguments, verification code, reference output, a figure of theoretical exponents, and the background inputs under `background/`. The inherited drafts of `background/one-more-term.pdf` and `background/rank-57.zip` were replaced by the published v1.0.0 files. The unpublished supporting manuscript `background/degree-48.pdf` (*The First Moving Competitor for Ordered Difference Chains*) is kept unchanged for self-contained verification. For a clean replay, extract the release ZIP, check the files with `sha256sum -c SHA256SUMS` and follow README.md.

The notes were prepared with AI assistance. The mathematical proofs await independent review. Nine-term recovery without a height objective or competitor cutoff, and the minimum number of observations for Hilbert-generic uniqueness at depths three and higher, remain unresolved.

Author — Gabriel Magalhães Nunes Guimarães · ORCID 0000-0001-6289-2233

License — CC BY 4.0

Repository — https://github.com/gabrielguimaraessani/ordered-chains-priorities

Related work — https://doi.org/10.5281/zenodo.25688384 · https://doi.org/10.5281/zenodo.25724338 · https://doi.org/10.5281/zenodo.25724452 · https://doi.org/10.5281/zenodo.25727710
