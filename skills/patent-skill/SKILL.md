---
name: patent-skill
description: Create, rewrite, or refine Chinese patent deliverables across claims, specification, formulas, and attached figures. Use when Codex needs to rebuild patent Word documents with native Word formulas, enforce Chinese patent formatting rules, expand or normalize claims/specification content, and redraw attached figures as native PowerPoint patent diagrams aligned with the patent logic.
---

# Patent Skill

Use this skill when a Chinese patent package needs end-to-end work across:

- `鏉冨埄瑕佹眰涔
- `璇存槑涔
- inline or display formulas
- `璇存槑涔﹂檮鍥綻 and `鎽樿闄勫浘`

## Core workflow

1. Read `references/patent-docx-rules.md` before editing claims or specification.
2. Read `references/patent-figure-rules.md` before editing attached figures.
3. Treat the claims and specification as the logic source of truth for figure flow, module relations, and variable naming.
4. Prefer rebuilding the Word documents with `scripts/rebuild_patent_docs_v7.py` instead of patching scattered formatting defects by hand.
5. Prefer rebuilding figures with `scripts/generate_patent_figures_ppt_native.py` so attached figures stay editable as native PowerPoint objects.
6. Use `scripts/postprocess_patent_docs.py` only as a cleanup pass after the main document build.
7. Use `scripts/refine_patent_package.py` only as a fallback or legacy compatibility pipeline.

## Document rules

- Chinese body text: Songti, small-four, `12pt`
- English letters/digits: `Times New Roman`, `12pt`
- Word formulas: native formulas only, `Cambria Math`
- Headers: single line spacing
- Page header font: Songti, third-size, bold
- Specification section headings such as `鎶€鏈鍩焋銆乣鑳屾櫙鎶€鏈痐銆乣鍙戞槑鍐呭`銆乣闄勫浘璇存槑`銆乣鍏蜂綋瀹炴柦鏂瑰紡`: top-aligned and bold
- Specification title: not bold unless explicitly requested

## Claims rules

- For method patents, keep the focus on the method rather than hardware padding.
- Keep the claim set compact, usually `7-10` claims unless the user asks otherwise.
- Expand claim 1 into separate step paragraphs.
- Put step expansions into dependent claims using substeps such as `S1-1`, `S1-2`, `S2-1`.
- Keep substeps one per paragraph with two-character first-line indent.
- Target claims length around `3000` Chinese characters unless the user requests a different range.

## Specification rules

- Follow the retained template's wording rhythm and structure.
- Insert both display formulas and inline variables as native Word formulas where appropriate.
- Recheck superscripts, subscripts, Greek symbols, and first-use variable explanations.
- Target specification length around `5000-10000` Chinese characters unless the user requests a different range.

## Figure rules

- Use native PPT shapes and connectors rather than raster screenshots.
- Keep figures black-and-white only: white background, black strokes, no gradients, no shadows.
- Use Chinese labels in Heiti-style visuals and English/math variables in `Times New Roman`.
- Keep variable labels readable and enlarge subscripts/superscripts together with the main symbol.
- Omit non-essential variables when they make the figure crowded.
- Use method text and claims order to determine figure logic before optimizing layout.
- State-transition figures may use diagonal arrows when needed; workflow figures should prefer clean horizontal or vertical arrows.

## Resources

- Main patent document builder: `scripts/rebuild_patent_docs_v7.py`
- Document cleanup helper: `scripts/postprocess_patent_docs.py`
- Formula script QA helper: `scripts/check_formula_scripts.py`
- Legacy patent builder: `scripts/refine_patent_package.py`
- Main patent figure builder: `scripts/generate_patent_figures_ppt_native.py`
- Document rules: `references/patent-docx-rules.md`
- Figure rules: `references/patent-figure-rules.md`
- Dependencies: `scripts/requirements.txt`

## Formula insertion implementation

- Native Word formulas must render as actual math structures, not as raw LaTeX strings placed inside a math object.
- It is invalid to emit visible text such as d^{RSU}_{\\alpha} or T_{ij}(k) as a single raw literal inside an equation object; superscripts, subscripts, fractions, Greek symbols, sums, mins, maxes, and comparison operators must be structurally encoded so Word displays them as math.
- Subscript/superscript parsing must not absorb adjacent function arguments or separators. For unbraced scripts, parse only one character or one command: `X_i(k)` must render as base `X` with subscript `i` followed by `(k)`, not as base `X` with subscript `i(k)`; likewise `(k),v_i(k)` must leave `(k),` outside the subscript and apply subscript only to `v`.
- Prefer the builder pattern already used in scripts/rebuild_patent_docs_v7.py, especially mixed paragraphs for inline formulas and dedicated display-formula paragraphs for standalone equations.
- After generation, inspect the output visually and verify representative formulas for subscripts, superscripts, fractions, and Greek letters before delivery. Include at least one function-form variable such as `X_i(k)=(\theta_i(k),v_i(k),\omega_i(k),d_i(k),t_i(k))` to catch subscript/function-argument mixing.
- Programmatically inspect representative OMML when possible: flag any subscript or superscript text that unexpectedly contains parentheses from function arguments, commas from neighboring variables, equality signs, or large formula fragments, except deliberate constructs such as `\max_{i\in G_V^\alpha(k)}` and `\sum_{m=n}^{n+N_P-1}`.
- Run `scripts/check_formula_scripts.py <docx...>` as a final QA pass when native Word formulas were generated or postprocessed; investigate any reported script that looks like `i(k)`, `(k),v`, or another neighboring fragment being attached to a subscript/superscript.
- If a formula-conversion dependency is missing, do not fall back to raw formula text inside a Word math object; instead stop and repair the conversion path or implement a structurally correct OMML builder first.
