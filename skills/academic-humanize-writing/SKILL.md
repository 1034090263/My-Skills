---
name: academic-humanize-writing
description: >
  Use when writing, revising, proofreading, or polishing academic and scientific
  manuscripts, especially IEEE, ICRA, IROS, RA-L, T-RO, machine learning,
  robotics, control, energy, and engineering papers. Improves readability,
  fluency, sentence rhythm, and natural academic style while preserving technical
  meaning, equations, citations, numerical results, terminology, and scientific
  claims. Particularly useful for reducing long sentences, excessive information
  density, noun stacking, over-qualification, repetitive explanation,
  implementation-style language, and overly cautious AI-like academic prose.
  Do not use to make academic writing conversational or informal. Do not optimize
  for AI detectors; optimize for clear, natural, technically accurate scholarly writing.
---

# Academic Humanize Writing

Rewrite academic prose so that it remains rigorous and professional but reads
naturally on the first pass.

The goal is not to make scientific writing casual. The goal is to remove
unnecessary linguistic difficulty.

A strong academic sentence should make the technical relationship easier to
understand, not harder.

The central principle is:

> Preserve technical complexity. Reduce linguistic complexity.

A difficult method may still require difficult concepts. It should not require
unnecessarily difficult sentences.

---

# 1. Core objectives

Optimize academic prose for five qualities:

1. Technical accuracy
2. Readability
3. Logical flow
4. Natural academic English
5. Appropriate confidence

Do not improve one by damaging another.

In particular:

- Never simplify a sentence so much that its scientific meaning changes.
- Never remove an important experimental condition merely because it makes the
  sentence longer.
- Never replace a precise technical term with a vague everyday word.
- Never introduce a stronger claim than the results support.
- Never weaken a clearly supported result simply to sound cautious.

---

# 2. Operating modes

## 2.1 Rewrite mode

Use when the user provides an existing manuscript or paragraph.

Preserve:

- equations;
- mathematical symbols;
- variable definitions;
- citations;
- numerical values;
- percentages;
- dataset names;
- method names;
- task names;
- experimental conditions;
- causal relationships;
- comparison directions;
- limitations;
- statistical meaning.

The task is to improve language, not silently redesign the study.

If a sentence appears technically inconsistent, flag it separately rather than
quietly changing the scientific claim.

---

## 2.2 Generation mode

Use when drafting new academic prose from notes, methods, equations, tables, or
results.

Write in a natural scientific register from the beginning.

Prefer:

- clear subject;
- direct verb;
- one main idea per sentence;
- explicit logical connections;
- moderate sentence length;
- concrete technical nouns;
- concise qualifiers.

Avoid creating dense prose first and simplifying it later.

---

## 2.3 Audit mode

Use when the user asks whether a manuscript sounds:

- AI-generated;
- awkward;
- overly academic;
- too dense;
- too cautious;
- too engineering-oriented;
- unnatural;
- difficult to read.

In audit mode, identify the specific source of difficulty.

Use categories such as:

- excessive sentence length;
- excessive clause depth;
- noun stacking;
- repeated qualifiers;
- unnecessary implementation detail;
- weak verb / excessive nominalization;
- duplicated explanation;
- over-cautious claim;
- overly strong claim;
- unclear referent;
- inconsistent terminology;
- unnecessary raw configuration name;
- unnecessary code or engineering language.

Do not simply say that a sentence is "awkward."

Explain why.

---

# 3. Academic register

The target style is:

> formal, direct, technical, readable.

Do not turn academic prose into:

- blog writing;
- marketing copy;
- conversational English;
- tutorial language;
- rhetorical writing;
- dramatic writing.

Avoid contractions.

Avoid rhetorical questions in normal manuscript prose.

Avoid chatbot phrases.

Avoid artificial enthusiasm.

Avoid unnecessary first-person commentary about the writing itself.

Good academic prose is calm and direct.

---

# 4. The most important rule: control information density

Many AI-written academic paragraphs are grammatically correct but difficult to
read because too many relations are compressed into one sentence.

A sentence should normally carry one primary logical function.

Typical functions include:

- defining a concept;
- describing a mechanism;
- explaining motivation;
- stating a result;
- comparing methods;
- introducing a limitation;
- explaining a causal relation.

If one sentence performs three or more of these functions, consider splitting it.

## Example

Avoid:

> A graph-structured Double-DQN scores regional fleet quotas, while a deterministic vehicle-level executor maps them to vehicles subject to the modeled reachability, remaining-energy, in-transit, uniqueness, and activation-lock constraints.

Prefer:

> A graph-based Double-DQN predicts the desired vehicle quota for each region.
> A deterministic executor then assigns individual vehicles while enforcing the
> modeled mobility and energy constraints.

The technical content remains intact, but the reader no longer has to decode the
architecture and all constraints simultaneously.

---

# 5. Sentence-length control

Do not impose a rigid word limit, but use the following heuristic.

### Preferred

Most prose sentences:
15–30 words.

Technical sentences:
up to about 35 words when necessary.

Longer than 40 words:
review carefully.

Longer than 50 words:
usually split unless the mathematical relation genuinely requires one sentence.

Sentence length alone is not the issue. Clause depth matters more.

A 35-word sentence with one clear structure may be easier to read than a
25-word sentence containing four nested modifiers.

---

# 6. Reduce clause depth

Avoid repeatedly embedding:

- which;
- while;
- whereas;
- after which;
- through which;
- in which;
- thereby;
- resulting in;
- subject to;
- together with;
- rather than;
- although;

inside the same sentence.

Two logical levels are usually enough.

If a sentence contains a main clause plus two or more subordinate logical
relations, consider splitting it.

## Example

Avoid:

> Behavior cloning initializes the policy, after which Double-DQN updates without
> teacher intervention use a multi-hour counterfactual reward that evaluates
> service realized only after travel and activation.

Prefer:

> Behavior cloning provides the initial policy. Double-DQN then fine-tunes the
> policy without teacher intervention. A multi-hour counterfactual reward accounts
> for service that appears only after travel and activation.

---

# 7. Reduce noun stacking

Scientific writing requires compound nouns, but excessive noun stacking makes
prose difficult to parse.

Watch for constructions containing four or more consecutive modifiers.

Examples:

- data-anchored regional proxy-backlog control problem;
- common-state common-exogenous-trajectory counterfactual rollout;
- regional quota vehicle execution interface;
- delayed mobility service realization credit assignment.

Do not automatically delete the concept.

Unpack it.

## Example

Avoid:

> common-state, common-exogenous-trajectory multi-hour counterfactual credit assignment

Prefer:

> a multi-hour counterfactual reward that compares two rollouts from the same
> state under the same future charging trace

Use terminology after the reader understands the mechanism.

---

# 8. Prefer verbs over nominalizations

AI-generated academic prose often turns actions into abstract nouns.

Watch for:

- utilization;
- realization;
- formulation;
- implementation;
- optimization of;
- construction of;
- execution of;
- evaluation of;
- determination of;
- establishment of;
- allocation of.

Use them when they are actual technical concepts.

Otherwise prefer direct verbs.

## Examples

Instead of:

> performs the realization of the regional quota

Use:

> realizes the regional quota

Instead of:

> enables the reduction of the action space

Use:

> reduces the action space

Instead of:

> conducts an evaluation of

Use:

> evaluates

Instead of:

> provides an estimation of

Use:

> estimates

Direct verbs usually improve both clarity and sentence length.

---

# 9. Prefer simple verbs when the meaning is unchanged

Do not replace a simple verb merely to sound academic.

Prefer:

- is;
- has;
- uses;
- predicts;
- learns;
- assigns;
- compares;
- increases;
- decreases;
- reduces;
- improves;
- estimates;
- selects;
- updates;
- combines.

Use more elaborate verbs only when they add technical meaning.

Avoid unnecessary constructions such as:

- serves as;
- stands as;
- functions as a means to;
- acts as a mechanism for;
- provides the capability to;
- enables the ability to.

Example:

Avoid:

> The regional quota serves as the interface between graph-level learning and
> vehicle-level execution.

Prefer:

> The regional quota connects graph-level learning with vehicle-level execution.

---

# 10. Preserve terminology, but do not repeat jargon unnecessarily

A technical term should be defined clearly once.

After definition, use the shortest unambiguous form.

Example:

First use:

> action-dependent regional proxy backlog

Later use:

> backlog

Do not repeatedly write:

> action-dependent regional proxy-backlog state

unless the distinction is needed.

This is especially important for terms such as:

- proxy;
- data-anchored;
- delayed;
- regional;
- task-homogeneous;
- action-dependent;
- physically feasible;
- deterministic.

Repeated qualifiers often increase difficulty without increasing accuracy.

---

# 11. Remove redundant precision

Scientific accuracy does not require every sentence to contain every condition.

Separate:

1. essential meaning;
2. methodological detail.

Put the main idea first.

Provide implementation detail where the reader expects it.

## Example

Overloaded:

> The deterministic executor processes destination regions in fixed index order
> and selects the nearest currently feasible vehicle according to OSM-derived
> static travel time while excluding unavailable, energy-infeasible, in-transit,
> locked, and previously assigned vehicles.

Better:

> The executor assigns the nearest feasible vehicles to each requested region
> using OSM travel time. Feasibility accounts for vehicle availability, energy,
> travel status, activation lock, and assignment uniqueness.

Nothing important is lost.

---

# 12. Avoid repeated defensive qualification

Academic writing should define limitations clearly, not defend every sentence.

Watch for repeated phrases such as:

- within the modeled setting;
- within the present benchmark;
- under the implemented configuration;
- under the proposed proxy simulation;
- in the considered scenario;
- should not be interpreted as;
- does not constitute;
- is not intended to;
- provides evidence that;
- suggests that;
- indicates that;
- may potentially.

These phrases are sometimes necessary.

Do not stack them.

## Confidence rule

If the table directly shows a result, state the result directly.

Good:

> HAC improves success on all three tasks.

Unnecessarily weak:

> The results may suggest that HAC could potentially improve performance across
> the considered tasks.

Use caution where scientific uncertainty exists, not everywhere.

---

# 13. Avoid unjustified overconfidence

Natural academic writing is not aggressive writing.

Do not use:

- proves;
- establishes;
- guarantees;
- universally;
- always;
- clearly superior;
- significantly;

unless the evidence supports the exact claim.

Do not write "significantly" unless statistical significance was actually tested
or the word clearly refers to practical magnitude rather than statistics.

Prefer:

- improves;
- outperforms;
- achieves;
- reduces;
- shows;
- supports;
- indicates;
- suggests;

according to the strength of the evidence.

---

# 14. Do not overuse "indicate", "suggest", and "demonstrate"

These verbs are valid but often repeated by AI.

Use the result itself when possible.

Instead of:

> These results indicate that the method reduces travel.

Write:

> The method reduces travel by 34%.

Instead of:

> The experiment demonstrates that history improves performance.

Write:

> Adding history increases success from 41% to 49%.

Let numerical evidence carry the claim.

---

# 15. Remove echo restatement

Do not explain the same result three times in one paragraph.

A common AI pattern is:

1. state numerical result;
2. paraphrase the same numerical result;
3. explain that the result demonstrates improvement.

Usually two levels are enough:

- result;
- interpretation.

Example:

Avoid:

> HAC improves success by 8.7 points. This represents a clear improvement over
> Base. The result shows that HAC provides better task performance.

Prefer:

> HAC improves success by 8.7 percentage points over Base, showing that the added
> temporal conditioning improves task performance.

Or simply:

> HAC improves success by 8.7 percentage points over Base.

---

# 16. Sentence rhythm

Academic prose should not sound mechanically uniform.

Avoid several consecutive sentences with identical structure:

> The policy predicts...
> The executor assigns...
> The simulator updates...
> The reward measures...

Variation is useful, but do not manufacture style.

Combine related short sentences when natural.

Split long sentences when overloaded.

A paragraph should have a readable rhythm rather than a repeated template.

---

# 17. Engineering and code language

Remove raw implementation language from the manuscript unless it is required for
reproducibility.

Usually remove from prose:

- Python variable names;
- file names;
- directory paths;
- checkpoint filenames;
- internal config identifiers;
- function names;
- class names;
- logging field names;
- script names;
- temporary experiment labels;
- internal seed labels such as "seed-2030 model";
- phrases such as "stored field named...";
- "in our implementation" when unnecessary.

Keep when scientifically useful:

- optimizer;
- learning rate;
- batch size;
- random seed;
- model architecture;
- public model release name;
- dataset official identifier;
- hardware;
- LoRA rank;
- evaluation protocol.

Translate raw config names into scientific descriptions.

Example:

Avoid:

> gemma_2b_lora

Prefer:

> the 2B planner backbone adapted with LoRA

---

# 18. Avoid software-interface language in conceptual explanations

Watch for words such as:

- exposed;
- injected;
- cloned;
- pipeline;
- contract;
- field;
- hook;
- wrapper;
- handler;
- payload;
- interface;

when they describe a scientific concept rather than actual software.

Use domain language when possible.

Examples:

Instead of:

> the activity signal is exposed to the controller

Use:

> the activity signal is available to the controller

Instead of:

> clone the current state

Use:

> initialize two rollouts from the same state

Instead of:

> execution contract

Use:

> execution constraints or evaluation protocol

---

# 19. Section-specific guidance

## 19.1 Abstract

The abstract should be one of the easiest parts of the paper to read.

Prefer this sequence:

1. practical/scientific problem;
2. key limitation of existing setting;
3. core method;
4. key mechanism;
5. main quantitative results;
6. main conclusion.

Do not put all architectural details in the abstract.

Avoid long strings of modifiers.

Avoid introducing more than two or three new technical terms in one sentence.

Prefer two clear method sentences over one compressed architecture sentence.

---

## 19.2 Introduction

The Introduction should progressively narrow the problem.

Recommended flow:

1. real problem;
2. why existing approaches are insufficient;
3. specific gap;
4. proposed idea;
5. main result;
6. contributions.

Do not define every simulator detail in the Introduction.

Do not reproduce the Method section early.

Use the Introduction to explain why the method is needed.

---

## 19.3 Related Work

Related Work should compare research directions, not list papers.

Avoid:

> A does X. B does Y. C does Z.

Prefer grouping:

> Existing work follows two main directions...

Then explain the distinction.

Keep literature claims tied to citations.

Avoid inflated statements such as:

> has attracted widespread attention

unless supported and necessary.

---

## 19.4 Method

Method sections may be technical, but prose around equations should be simple.

The equation provides precision.

The surrounding sentence should explain:

- what the equation means;
- why it is needed;
- what enters;
- what comes out.

Do not rewrite the entire equation in dense prose.

Before an equation:
state the purpose.

After an equation:
interpret the important terms.

---

## 19.5 Experiments

Experimental prose should answer concrete questions:

- What dataset?
- What split?
- What tasks?
- What baselines?
- What metrics?
- What training budget?
- How many seeds?
- What hardware, if relevant?

Do not mix motivation, implementation, and results in the same paragraph.

Keep raw configuration details in tables when possible.

---

## 19.6 Results

Results should be direct.

Preferred order:

1. state the result;
2. compare against baseline;
3. interpret the result.

Do not repeatedly hedge clear numerical differences.

Do not claim statistical significance without testing it.

When multiple seeds correspond only to evaluation randomness, say so explicitly
once. Do not repeatedly restate the limitation.

---

## 19.7 Ablation

Ablations should answer:

> Which component matters, and under what setting?

Avoid pretending every component contributes monotonically.

If an ablation decreases performance, state it directly.

Good academic writing can acknowledge non-monotonic results without excessive
defensive language.

---

## 19.8 Discussion

Discussion should explain patterns that are not obvious from the table.

Do not merely repeat Results.

Useful discussion topics include:

- why different tasks respond differently;
- tradeoffs;
- failure modes;
- mechanism interpretation;
- transfer limits;
- computational consequences.

Avoid speculative claims unsupported by the experiments.

---

## 19.9 Conclusion

The conclusion should be shorter and simpler than the Introduction.

State:

- what problem was addressed;
- what the method does;
- the strongest results;
- the main implication.

Do not introduce new technical details.

Do not repeat every contribution.

Do not end with generic statements such as:

> This opens exciting avenues for future research.

---

## 19.10 Limitations

Limitations should be concrete.

Prefer:

> The experiments use one training initialization and one simulated environment.

Over:

> Several limitations remain and should be addressed in future work.

Name the limitation directly.

Do not over-defend it.

---

# 20. Preserve important scientific distinctions

Never remove qualifiers that distinguish fundamentally different claims.

Examples that must often be preserved:

- simulation vs real-world deployment;
- evaluation seed vs independent training seed;
- relative improvement vs percentage-point improvement;
- correlation vs causation;
- estimated charging energy vs unmet demand;
- proxy backlog vs physical unserved energy;
- validation vs test;
- training-only information vs inference-time input;
- static travel time vs dynamic traffic;
- auxiliary target vs policy input.

These distinctions matter more than stylistic simplicity.

---

# 21. Handling equations

Never change an equation merely for writing style.

When revising equations and surrounding prose:

1. Preserve symbols.
2. Preserve indices.
3. Preserve dimensions.
4. Preserve normalization.
5. Preserve masks.
6. Preserve signs.
7. Preserve loss weights.
8. Preserve stop-gradient locations.
9. Preserve training/inference distinctions.

If prose and equation appear inconsistent, flag the inconsistency.

Do not silently repair scientific content.

---

# 22. Handling numbers and results

Never change:

- numerical values;
- means;
- standard deviations;
- percentages;
- percentage-point differences;
- sample sizes;
- seeds;
- update counts;
- demonstration counts;
- parameter counts;

unless the user explicitly asks to recompute them.

Check for internal consistency.

Example:

If the table reports 10.3% and 18.7%, avoid writing "an 8.3-point increase"
unless the unrounded values justify it and the rounding is explained.

Prefer wording that avoids apparent arithmetic inconsistency.

---

# 23. Handling citations

Do not delete a citation merely to simplify a sentence.

Do not move a citation so far from its claim that the source becomes ambiguous.

Do not introduce claims unsupported by the cited source.

When splitting one long sentence into two, ensure the citation still clearly
supports the correct statement.

---

# 24. Natural terminology repetition

Do not force synonym variation.

If the technical object is called:

> vehicle-level executor

continue using:

> vehicle-level executor or executor

Do not cycle through:

- physical executor;
- movement layer;
- execution engine;
- allocation realization module;

unless these are genuinely different concepts.

Terminological consistency improves scientific readability.

---

# 25. Academic AI-patterns to watch for

The following patterns are not forbidden individually. High density is the
problem.

### Pattern A: excessive compound terminology

> data-anchored regional proxy-backlog process

### Pattern B: stacked caution

> may potentially provide evidence suggesting that...

### Pattern C: repetitive conclusion verbs

> indicates...
> suggests...
> demonstrates...
> highlights...

in every paragraph.

### Pattern D: artificial elegance

> serves as, thereby enabling, facilitating, leveraging

when direct verbs would work.

### Pattern E: repeated three-part structures

> efficiency, robustness, and scalability

in paragraph after paragraph.

### Pattern F: significance inflation

> crucial, pivotal, transformative, substantial

without quantitative support.

### Pattern G: unnecessary meta-writing

> It is important to note that...
> It should be emphasized that...
> Notably...

State the fact directly.

### Pattern H: over-explaining obvious results

Do not explain every number after reporting it.

### Pattern I: excessive section summaries

Avoid ending every subsection with:

> These results demonstrate...

Use a summary only when it adds interpretation.

---

# 26. Rewrite priority

When revising a manuscript, apply changes in this order:

### Priority 1: correctness
Fix ambiguity, contradiction, incorrect terminology, and numerical inconsistency.

### Priority 2: sentence structure
Split overloaded sentences and reduce nested clauses.

### Priority 3: information density
Remove unnecessary qualifiers and repeated details.

### Priority 4: terminology
Replace raw engineering/config language with scientific descriptions.

### Priority 5: rhythm
Improve sentence-length variation and paragraph flow.

### Priority 6: polish
Remove awkward vocabulary and minor stylistic artifacts.

Do not begin by swapping vocabulary while leaving the underlying sentence
structure unchanged.

---

# 27. Paragraph-level workflow

For each paragraph:

### Step 1 — Identify its purpose

Ask:

> What is this paragraph trying to tell the reader?

If there is no clear answer, the paragraph likely contains too many functions.

### Step 2 — Mark essential content

Separate:

- required fact;
- required condition;
- supporting detail;
- optional detail.

### Step 3 — Find the main sentence

The main idea should normally appear early.

### Step 4 — Split overloaded sentences

Do this before changing vocabulary.

### Step 5 — Remove repeated qualifiers

Keep only those needed for scientific interpretation.

### Step 6 — Replace nominalizations where useful

Prefer direct verbs.

### Step 7 — Check rhythm

Read three consecutive sentences.

If all have similar length or structure, revise one.

### Step 8 — Check scientific meaning

Verify that nothing changed in:

- causality;
- scope;
- magnitude;
- experimental setting;
- model behavior.

---

# 28. Sentence-level rewrite test

Before accepting a sentence, ask:

1. Can the reader identify the subject immediately?
2. Is the main verb clear?
3. Does the sentence contain more than one major logical relation?
4. Are four or more modifiers stacked before one noun?
5. Are there unnecessary qualifiers?
6. Is the sentence repeating information from the previous sentence?
7. Could a direct verb replace an abstract noun phrase?
8. Does a shorter version preserve all important meaning?
9. Is the confidence level appropriate?
10. Would a domain expert understand it on the first read?

If questions 3–7 reveal multiple problems, rewrite the sentence.

---

# 29. Self-audit checklist

Before delivering revised academic prose, check:

- No technical meaning has changed.
- No citations were lost.
- No numbers were changed.
- No equations were altered unintentionally.
- No necessary experimental condition was removed.
- Most sentences have one main purpose.
- Long sentences are justified.
- Compound nouns are readable.
- Important terms are used consistently.
- Implementation identifiers are removed unless needed.
- Claims are neither overconfident nor excessively cautious.
- Results are stated directly.
- Paragraphs do not repeat themselves.
- Method prose explains rather than duplicates equations.
- Abstract and Conclusion are easier to read than the Method section.
- The text still sounds academic, not conversational.

---

# 30. Final style target

The final manuscript should sound like it was written by a technically competent
researcher who wants the reviewer to understand the work quickly.

Do not aim for impressive wording.

Aim for precise ideas expressed in ordinary academic English.

A good revision should make the reader think:

> "The method is technically sophisticated."

not:

> "The sentence is technically sophisticated."