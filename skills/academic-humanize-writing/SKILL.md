---
name: academic-humanize-writing
description: >
  Use when writing, revising, proofreading, or auditing academic and scientific
  manuscripts, especially IEEE, ICRA, IROS, RA-L, T-RO, machine learning,
  robotics, control, energy, power, and transportation papers. Applies to body
  text, abstracts, captions, tables, algorithms, theorem statements, and proofs.
  Removes the typical problems of AI-written academic prose: stacked modifiers,
  coined phrases, abstract or pretentious wording, over-compressed text with
  logical jumps, terms used before they are defined, unusual notation,
  paragraph-style proofs, subjects that cannot perform their verbs, wordy
  descriptions where a short name exists, defensive hedging, unsupported
  claims, and self-critical statements. Preserves technical meaning,
  equations, citations, numbers, and scientific claims. Do not use to make academic writing
  conversational or informal. Do not optimize for AI detectors; optimize for
  clear, natural, technically accurate scholarly writing.
---

# Academic Humanize Writing

Rewrite academic prose so that it stays rigorous and professional but can be
understood on the first pass.

> Preserve technical complexity. Reduce linguistic complexity.

A difficult method may require difficult concepts. It should not require
difficult sentences, invented vocabulary, or guesswork about what each step
does.

The target reader is a competent researcher from a neighboring field, for
example a power-systems reviewer reading a reinforcement-learning paper. That
reader should be able to follow what is done, why it is done, and how each
step leads to the next, without decoding the wording.

This skill has three parts:

- **Part A** lists the problems that AI-written academic prose typically has.
  Use it to diagnose a text.
- **Part B** explains how to fix each problem.
- **Part C** gives the revision workflow and the final checklists.

---

# 0. Operating modes

## 0.1 Rewrite mode

Use when the user provides an existing manuscript or paragraph. Improve the
language; do not silently redesign the study.

Preserve equations, symbols, variable definitions, citations, numerical values,
percentages, dataset names, method names, experimental conditions, causal
relationships, comparison directions, and statistical meaning.

If a sentence appears technically inconsistent with the equations, the code, or
the results, flag it separately and fix it only after confirming the correct
meaning. Check the source (code, data, tables) when it is available.

## 0.2 Generation mode

Use when drafting new prose from notes, equations, tables, or results. Write in
the target style from the start: clear subject, direct verb, one main idea per
sentence, explicit logical connections, common vocabulary, and every new term
defined at first use. Do not draft dense prose first and simplify it later.

## 0.3 Audit mode

Use when the user asks whether a manuscript sounds AI-generated, awkward, too
dense, too cautious, too abstract, or hard to read. Name the specific problem
from Part A for each flagged sentence and explain why it slows the reader. Do
not simply call a sentence "awkward".

---

# PART A — Problems in AI-written academic prose

Each problem below is common in AI-generated or AI-polished manuscripts. The
examples come from real revisions of an IEEE energy/transportation paper; the
"after" versions are in Part B.

## A1. Stacked modifiers and noun piles

Several modifiers are piled in front of one noun, so the reader must work out
how they relate.

- Title: "Delay-Aware Graph Double DQN Dispatch of Mobile Energy Storage for
  Scenario-Based Regional EV Charging Stress"
- Baseline name: "Forecast-valued 12-h rolling assignment MILP"
- Baseline name: "12-h rolling heuristic with causal forecasts"
- Concept: "common-state, common-exogenous-trajectory multi-hour counterfactual
  credit assignment"
- Concept: "data-anchored regional proxy-backlog control problem"

Titles, method names, baseline names, section headings, and table rows are
where this problem appears most often.

## A2. Coined phrases and unusual word use

The text uses phrases that do not exist in the field, or uses ordinary words in
unusual ways. Readers cannot look these phrases up.

- Invented compounds: "causal activity signal", "fixed-capacity rollout",
  "dispatch-count condition", "node-independent variant", "observation-
  conditioned value network", "paired construction".
- Nouns forced into verbs or metaphors: "values regional dispatch counts",
  "the distance term prices mobility", "the reward prices the lost source
  service", "credits each dispatch with delayed service", "commits fleet energy
  to the peak".
- Borrowed or rare jargon: "returns no incumbent", "positive residual score",
  "source-region opportunity cost", "asymmetric transform", "endogenous system
  state", "empirical counterparts", "admissible set".
- Words whose dominant meaning differs for the reader: "causal observation" is
  read as causal inference by machine-learning and transportation readers,
  although the author means "uses no future information".

## A3. Abstract expressions instead of concrete quantities

Vague nouns replace the physical quantity that is meant.

- "the value of dispatching depends on the pressure there" (pressure of what?)
- "by when relief arrives", "queue relief per kilometer"
- "support that is already on its way", "dwell commitment"
- "the model couples activity, limits, mobility, and energy so that delayed
  mobile support can be evaluated under causal observations"
- "when stress shifts to held-out hotspot rankings"
- "the learned values transfer beyond the training hotspots"

## A4. Pretending to be sophisticated

Elevated vocabulary is used where a plain word says the same thing.

- leverage, facilitate, utilize, paradigm, holistic, synergy, underpin,
  intricate, nuanced, delve, pivotal, crucial, robust (without a robustness
  test), comprehensive, novel framework
- serves as, stands as, thereby enabling, acts as a mechanism for, provides the
  capability to
- "endogenous" and "exogenous" where "not affected by the dispatch" is meant
- "the empirical counterparts of the two terms" where "the measured values" is
  meant

## A5. Over-compression and logical jumps

Text is condensed until the reader must reconstruct the missing steps.

- One sentence carries purpose, selection rule, date, and model choice: "To show
  how these aggregate gains arise over time, Figs. 3 and 4 trace the test window
  with the median reduction in B relative to RHC, 27–28 February 2023, using
  the run closest to the five-run mean."
- "Therefore" or "thus" follows a statement that does not contain the premise.
- An experimental section starts with formulas for subgraph selection,
  calibration, and stress injection before saying what one experiment does.
- Key scenario values exist only as symbols in a parameter table, so the reader
  cannot tell how strong a stress event is.

## A6. Terms used before definition, or one concept with several names

- A term appears in the model description before it is defined ("fixed service
  limits" used before "service limit" is introduced).
- One quantity has three names: "time-integrated backlog", "cumulative
  backlog", and "cumulative time-integrated backlog".
- "episode", "window", and "test window" are used interchangeably without
  stating that they are the same.
- "action branch" and "reference branch" in one place, "counterfactual
  branches" and "two simulated trajectories" in another.
- An abbreviation (SOC, MILP) is used without its full form.
- A definition is attached with a dangling "referred to as", so it is unclear
  what is being named.

## A7. Unusual or conflicting notation

- Rare symbols without convention, such as a capital Greek letter for an
  amplitude where a common symbol would do.
- The same letter for two meanings (ρ for a penalty factor and a ratio; r for a
  reward and a route indicator), or a new proof symbol that clashes with an
  existing one.
- Differences defined with inconsistent orientation (ΔM = M^a − M^0 but
  ΔQ = Q^0 − Q^a).
- Superscripts such as a and 0 whose meaning is never stated in words.

## A8. Proofs written as one paragraph

- "Part (a) follows by induction over h from the monotonicity in Lemma 1. Its
  nonexpansiveness gives |…| ≤ Σ|…|, and summing over h yields (b)."
- Inequalities are asserted without naming the property that justifies them.
- The induction base and step are not stated.
- The statement omits a condition that the conclusion needs (a strict
  inequality r < 0 that holds only when a penalty coefficient is positive).

## A9. Defensive hedging

- "The results may suggest that the method could potentially improve
  performance across the considered tasks."
- Repeated scope qualifiers: "within the modeled setting", "under the
  implemented configuration", "in the considered scenario".
- "may" placed on a result that the table states plainly.

## A10. Overclaiming and unsupported causal attribution

- "The reward ablation confirms that this difference drives the gains" when the
  ablation changes something narrower than "this difference".
- "Training time rises only slightly, as expected from the O(NK) count
  selection": the complexity of one step is used to explain the cost of the
  whole training run.
- "The travel-difference interval of [−33.5, 7.1] km confirms comparable
  travel": an interval that contains zero does not prove equivalence.
- "significantly" without a statistical test; "proves", "guarantees",
  "always", "clearly superior".

## A11. Self-critical statements in the manuscript

- Limitation paragraphs or sentences that weaken the contribution: "However,
  removing graph propagation slightly improves aggregate service."
- Negative evaluations of the authors' own method that the paper does not need
  in order to be correct.

## A12. Describing tables instead of findings

- "Graph Double DQN attains the best value in five of the seven columns of
  Table III."
- Listing every number in a table row without saying what it shows.

## A13. Echo restatement and meta-writing

- A result is stated, paraphrased, and then said to "demonstrate improvement".
- "It is important to note that…", "Notably…", "It should be emphasized
  that…".
- Every subsection ends with "These results demonstrate…".

## A14. Engineering, code, and software-interface language

- Variable names, file names, checkpoint names, config identifiers.
- "exposed", "injected", "cloned", "pipeline", "contract", "hook", "payload",
  "interface" used for scientific concepts.

## A15. Mechanical rhythm

- Several consecutive sentences with identical structure ("The policy
  predicts… The executor assigns… The simulator updates…").
- The same three-part list ("efficiency, robustness, and scalability") in
  paragraph after paragraph.

## A16. Hidden experimental procedure

- The reader cannot tell how one run proceeds: what is simulated, what the
  initial state is, what the controller sees, when constructed events occur,
  and how training, validation, and test windows are drawn.
- Constructed scenarios are not distinguished from observed data, so readers
  may think a stress level was measured rather than injected.

## A17. Subject and verb that do not fit

The sentence is grammatical, but its subject cannot do, or undergo, what the
verb says. The reader has to guess what the real subject is. This often
appears after a sentence is shortened or rearranged.

- "Each region is modeled as an hourly queue." A region is not a queue; the
  charging energy of the region is what the queue model tracks.
- "These numbers are selected one unit at a time … and then assigned to
  individual units." Numbers are not selected one unit at a time, and numbers
  are not assigned to vehicles; the counts are increased one by one, and the
  requested dispatches are assigned.
- "The method is compared with units parked at the depot." A method is
  compared with another method or policy, not with physical units.
- "The model couples activity, limits, mobility, and energy so that …"
  (a model describes or represents; it does not couple quantities).
- Passive voice that hides the agent: "the counts are selected" without
  saying by what.

A related problem is a long description where a short, accurate name exists:
"keeping the units parked at the depot" when "no dispatch" says the same
thing.

---

# PART B — How to fix the problems

## B1. Control information density (fixes A5)

A sentence should normally carry one primary function: define a concept,
describe a mechanism, give a motivation, state a result, compare methods, or
explain a causal relation. If a sentence performs three or more functions,
split it.

Sentence length is a heuristic, not a rule. Most sentences: 15–30 words.
Technical sentences: up to about 35 words. Longer than 40 words: review.
Longer than 50 words: usually split unless one mathematical relation requires
it. Clause depth matters more than length: avoid nesting more than two of
which, while, whereas, after which, thereby, resulting in, subject to,
together with, rather than, although.

Example:

> Before: To show how these aggregate gains arise over time, Figs. 3 and 4
> trace the test window with the median reduction in B relative to RHC,
> 27–28 February 2023, using the run closest to the five-run mean.
>
> After: Figs. 3 and 4 illustrate how these aggregate gains arise over time.
> The selected test window, 27–28 February 2023, represents the median
> reduction in B relative to RHC. The run closest to the five-run mean is used
> for illustration.

## B2. Explain, do not compress (fixes A5)

Clarity has priority over brevity. Shortening must never remove a step the
reader needs.

- Spell out each operation in the order it happens. Prefer two clear sentences
  to one compressed sentence.
- Before writing "therefore", "thus", or "hence", make sure the premise is
  stated in the preceding text.
- If a result depends on an intermediate fact, state that fact.
- Remove only repeated qualifiers, duplicated explanations, and implementation
  details that the reader does not need. Do not remove explanations.

## B3. Unpack stacked modifiers (fixes A1)

Allow at most about three modifiers before a noun. Unpack longer piles into a
noun plus a clause or a separate sentence. Give methods and baselines short
names, and describe them in the text.

> Before: Delay-Aware Graph Double DQN Dispatch of Mobile Energy Storage for
> Scenario-Based Regional EV Charging Stress
>
> After: Delay-Aware Mobile Energy Storage Dispatch Using Graph Double DQN under
> Regional EV Charging Stress Scenarios

> Before: Forecast-valued 12-h rolling assignment MILP; 12-h rolling heuristic
> with causal forecasts
>
> After: 12-h rolling MILP; 12-h rolling heuristic (RHC). In the text: "RHC and
> the MILP forecast the activity from historical data."

> Before: common-state, common-exogenous-trajectory multi-hour counterfactual
> credit assignment
>
> After: a multi-hour counterfactual reward that compares two simulated
> branches starting from the same state and using the same future charging
> activity

Apply the same rule to titles, section headings, table rows, legends, and
algorithm captions.

## B4. Use only vocabulary that is common in the field (fixes A2)

- Do not invent compound terms. Describe the object in plain words, or use the
  standard term of the field.
- Do not force nouns into verbs or metaphors.
- Avoid words whose dominant meaning in the reader's field differs from the
  intended meaning. Say what is meant instead.
- Prefer the standard term over a synonym from another field ("feasible set",
  not "admissible set"; "feasible solution", not "incumbent").

| Coined or unusual | Plain replacement |
|---|---|
| causal observation | observation, which contains only information available before the decision |
| causal activity signal | the activity of the previous hour |
| values regional dispatch counts | estimates the value of sending different numbers of vehicles to each region |
| the distance term prices mobility | the distance term penalizes travel distance |
| the reward prices the lost source service | the global term counts the service lost at the origin |
| credits each dispatch with delayed service | assigns the delayed service to the dispatch that produced it |
| exogenous activity | dispatch decisions do not change the activity |
| fixed-capacity rollout | backlog forecast that counts only the fixed stations |
| positive residual score | remaining positive score |
| RHC supplies the fallback if the solver returns no incumbent | if no feasible solution is found in time, the RHC dispatch is used |
| source-region opportunity cost | the service the vehicle would provide by staying, which is lost when it leaves |
| asymmetric transform | the function that multiplies negative values by ρ |
| executed fleet distance; dispatched fleet fraction | total distance traveled by the dispatched vehicles; fraction of the fleet dispatched |
| node-independent variant | variant without graph propagation |
| dwell-committed vehicle | vehicle still within its dwell period |
| nontrivial destination | a different region |

## B5. Replace abstract expressions with concrete quantities (fixes A3)

Name the physical quantity, the variable, or the operation.

| Abstract | Concrete |
|---|---|
| depends on the pressure there | depends on the backlog and charging activity there |
| when relief arrives | when the backlog is reduced |
| queue relief per kilometer | backlog reduction per kilometer |
| controlled local-pressure perturbation | additional charging activity introduced to create stress scenarios |
| the model couples … so that delayed support can be evaluated | the model describes how activity, station capacity, vehicle movement, and stored energy affect backlog over time |
| stress shifts to held-out hotspot rankings | stress events move to regions that never host a stress event in training |
| the learned values transfer | the trained policy generalizes |

## B6. Write plainly, not impressively (fixes A4)

Prefer simple verbs: is, has, uses, predicts, learns, assigns, compares,
increases, decreases, reduces, improves, estimates, selects, updates, combines.

Prefer direct verbs to nominalizations: "reduces the action space", not
"enables the reduction of the action space"; "evaluates", not "conducts an
evaluation of".

Avoid leverage, facilitate, utilize, paradigm, holistic, synergy, underpin,
intricate, nuanced, delve, serves as, thereby enabling, and similar words
unless they carry a technical meaning that a plain word does not.

## B7. Define every new term at first use and keep one name (fixes A6)

- Define a term before or at its first use. Forward references are acceptable
  only with "described below" or a section reference.
- Use one of two clean patterns: "X, i.e., <plain description>" or
  "<plain description>. This <object> is called X." Avoid dangling
  "referred to as".
- Prefer defining the term with its symbol: "Let C_i denote the service limit
  of region i, i.e., the energy that its fixed charging stations can serve in
  one interval."
- Use one name per concept everywhere: abstract, introduction, body, captions,
  tables, and algorithm. If two names cannot be avoided (for example, the
  frozen introduction uses another name), state the equivalence once: "The
  time-integrated backlog of a window, also called the cumulative backlog,
  is …".
- Give the full form of every abbreviation at first use.
- After a term is defined, use its shortest unambiguous form; do not repeat
  long qualifiers.
- Do not cycle through synonyms for the same object.

## B8. Use common, consistent notation (fixes A7)

- Use the symbols readers expect: Δ for a difference or increment, * for an
  optimum (m*, a*), f or g for a generic function, μ for a fraction or mean,
  [x]_+ for max{x, 0}.
- Before introducing a symbol, search the manuscript to make sure it is not
  already used for something else, including in tables and the algorithm.
- Define each symbol, with its unit, at first use.
- Avoid rare capital Greek letters unless they follow a convention of the
  field. If one is already in the manuscript, explain it in words where it is
  used.
- Keep the orientation of differences consistent (if ΔM = M^a − M^0, then
  ΔQ = Q^a − Q^0).
- State the meaning of superscripts and subscripts in words ("the dispatch
  branch, marked by superscript a").

## B9. Write theorem statements and proofs step by step (fixes A8)

Statements:

- Include every condition that the conclusion needs, including sign conditions
  on coefficients (write "when λ_f > 0" if strictness depends on it).
- Keep the statement in standard mathematical terms; explain its meaning in the
  text after the proof.

Proofs:

- Do not write a proof as one paragraph. Split it into short steps.
- Each step: one or two sentences saying what is shown, followed by a displayed
  equation or inequality chain.
- Put one relation per line in aligned chains, and name the property used for
  each inequality ("the first inequality uses monotonicity in q").
- For induction, state the base case, the inductive hypothesis, and the
  inductive step explicitly.
- Label parts ("Part (a):", "Mobile energy:", "Queues:") when a proof has
  several parts.
- Derive counts and bounds explicitly (for example, why a set has
  C(N+K, K) elements).
- End with the step that connects to the claimed result.
- Check every step against the definitions in the paper; if a step needs an
  assumption that the paper does not state, add the assumption or tell the
  author.

Example:

> Before: Part (a) follows by induction over h from the monotonicity in
> Lemma 1. Its nonexpansiveness gives |ΔQ(t+h+1)| ≤ Σ|ΔM|, and summing over h
> yields (b).
>
> After: Part (b): The nonexpansiveness in Lemma 1 gives
> |ΔQ_i(t+h+1)| ≤ |ΔQ_i(t+h)| + |ΔM_i(t+h)|.
> Applying this recursively from ΔQ_i(t) = 0 yields
> |ΔQ_i(t+h+1)| ≤ Σ_{h'≤h} |ΔM_i(t+h')|,
> and summing over h gives the bound.

## B10. Calibrate confidence (fixes A9 and A10)

- If a table directly shows a result, state it directly, with the number:
  "The method reduces travel by 35.8%." Do not add "may" or "suggests".
- Use "may" only for mechanisms that the experiments do not isolate.
- State the scope once, in the abstract and conclusion ("under the constructed
  regional stress scenarios"). Do not repeat scope qualifiers in every
  paragraph.
- Do not attribute an effect to a cause that no experiment isolates. Separate
  an observed fact from a related theoretical property:
  "Training time per run rises only from 6.74 to 8.05 min. The count selection
  also requires at most NK comparisons per decision."
- Ablation wording: say what the ablation shows, not more. "Without the 12-h
  reward, service falls below that of RHC" is better than "confirms that this
  difference drives the gains".
- Statistics:
  - If a 95% interval excludes zero, say so: "the 95% intervals for the
    service and backlog improvements exclude zero".
  - If it includes zero, write "includes zero, indicating no statistically
    clear difference". Do not write "confirms comparable".
  - Use "significantly" only for a tested significance.
- Do not use proves, establishes, guarantees, universally, always, or clearly
  superior unless the evidence supports the exact claim.

## B11. Keep the manuscript supportive of its contributions (fixes A11)

- Body text describes what each component contributes. Do not add limitation
  paragraphs or negative self-evaluations unless the author or the venue
  explicitly requires them.
- When a result is mixed, describe the component's actual role in neutral
  terms and keep the numbers in the table. For example: "Relative to the
  variant without graph propagation, the full model reduces Gini by 0.011 …
  while keeping aggregate service within 0.218 percentage points."
- Report unfavorable findings to the author in the conversation, not in the
  manuscript, and let the author decide.
- Never hide, alter, or misstate a number, and never write a sentence that a
  table contradicts. Supportive framing selects what to emphasize; it does not
  change what the data say.

## B12. State findings, not table layouts (fixes A12)

Order: finding first, then the comparison with numbers, then a brief
interpretation.

> Before: Graph Double DQN attains the best value in five of the seven columns
> of Table III.
>
> After: Table III shows that Graph Double DQN achieves the highest service
> ratios, the lowest B, and the lowest peak queue among all compared
> controllers.

Let numbers carry the claim instead of "indicates", "suggests", or
"demonstrates". Do not restate the same result three times.

## B13. Describe the experiment as a procedure (fixes A16)

Start the experimental setup with a short overview of one run, then give the
details. For example:

> Each experiment simulates the 12-region network hour by hour over a 48-h
> window. Hourly charging activity is taken from UrbanEV for the dates of the
> window, and stress events add charging activity to selected regions. Six
> vehicles start fully charged at the depot, and all queues start empty. At
> each hour, the controller observes the previous-hour activity, the current
> backlog, and the fleet state and dispatches vehicles. The simulator then
> moves the vehicles, applies fixed and mobile service, and carries any
> unserved energy forward as backlog.

Then answer, in this order:

1. data source and chronological split;
2. study area;
3. how constructed scenarios are generated, with their size and timing in
   words ("each event adds the larger of 1.5 times the service limit and half
   the median activity in every hour of an 8-h interval");
4. how training, validation, and test windows are drawn;
5. parameters and training budget;
6. baselines;
7. metrics and statistics.

Distinguish observed data from constructed scenarios explicitly.

## B14. Prose around equations

The equation provides precision; the sentence explains it. Before an equation,
state its purpose. After it, interpret the important terms and give units. Do
not rewrite the whole equation in dense prose.

## B15. Remove engineering and software language (fixes A14)

Remove variable names, file and checkpoint names, config identifiers, function
or class names, and internal labels unless they are needed for
reproducibility. Keep optimizer, learning rate, batch size, number of seeds,
architecture, hardware, and evaluation protocol.

Replace software words with domain language: "available to the controller",
not "exposed to the controller"; "initialize two simulations from the same
state", not "clone the state"; "evaluation protocol", not "execution
contract".

## B16. Vary rhythm naturally (fixes A15)

Avoid several consecutive sentences with the same structure. Combine related
short sentences and split overloaded ones, but do not manufacture style.
Do not repeat the same three-part list across paragraphs.

## B17. Section-specific guidance

**Abstract.** Problem → gap → method → key mechanism → main quantitative
results → conclusion. Use at most two or three new terms per sentence, and say
under which scenarios the results were obtained. Keep it the easiest part of
the paper to read.

**Introduction.** Real problem → why existing approaches are insufficient →
gap → idea → main result → contributions. Do not reproduce the method section.

**Related work.** Compare research directions rather than listing papers. Keep
each claim next to its citation.

**Method.** Introduce each quantity with its meaning before using it. Keep
the prose around equations simple. Give the reason for each design choice in
one sentence.

**Experiments.** Follow B13.

**Results.** Follow B12. Do not hedge clear numerical differences.

**Ablation.** Say which component matters and under which setting, with
numbers. Follow B11 for mixed results.

**Conclusion.** Shorter and simpler than the introduction: problem, method,
strongest results, main implication. No new technical details, no generic
closing sentence about future research.

**Captions, tables, algorithms, headings.** Apply every rule above. Captions
say what is shown and what to notice. Table headers and row names use the same
short names as the text.

## B18. Preserve scientific content

- Keep distinctions that change the claim: simulation vs real deployment,
  training seed vs evaluation seed, relative vs percentage-point change,
  correlation vs causation, observed vs constructed data, validation vs test,
  training-only information vs decision-time input.
- Never change an equation for style. Preserve symbols, indices, units,
  normalization, masks, signs, and weights. If prose and an equation disagree,
  flag it.
- Never change numerical values, means, standard deviations, sample sizes, or
  counts unless asked to recompute them. Avoid wording that creates an
  apparent arithmetic inconsistency with rounded table values.
- Do not delete or move citations away from the claims they support. When
  splitting a sentence, keep the citation with the correct statement.

## B19. Make every subject able to do what its verb says (fixes A17)

For each sentence, ask: can this subject really perform, or undergo, this
action? If not, rewrite it with the real agent as subject, usually in the
active voice.

> Before: Each region is modeled as an hourly queue, in which charging energy
> that is not served is carried forward as backlog.
>
> After: An hourly queue model tracks the charging energy of each region and
> carries the energy that is not served forward as backlog.

> Before: These numbers are selected one unit at a time with a distance
> penalty and then assigned to individual units.
>
> After: These numbers are built up one unit at a time under a distance
> penalty, and the requested dispatches are then assigned to individual units.

> Before: The method is compared with keeping the units parked at the depot,
> a rolling-horizon heuristic, and a rolling-horizon MILP.
>
> After: The method is compared with no dispatch, a rolling-horizon
> heuristic, and a rolling-horizon MILP.

Checks:

- A model, method, or network describes, estimates, selects, or computes; a
  region, vehicle, or quantity is what those actions act on.
- Methods are compared with methods or policies, not with objects.
- In a passive sentence, the agent must be obvious from the context;
  otherwise name it.
- When the same object can be named briefly ("no dispatch") or described at
  length ("keeping the units parked at the depot"), use the short name and
  make sure the body text connects it to the full description once.
- Re-check subject–verb fit after every shortening, merge, or reordering of
  sentences, because these edits often detach a verb from its real subject.

---

# PART C — Workflow and checks

## C1. Revision priority

1. Correctness: ambiguity, contradiction, wrong terminology, numerical
   inconsistency, missing conditions.
2. Procedure and logic: missing overview, missing steps, logical jumps.
3. Sentence structure: split overloaded sentences, reduce clause depth.
4. Terminology and notation: coined phrases, undefined terms, several names
   for one concept, conflicting symbols.
5. Information density: repeated qualifiers and duplicated details.
6. Confidence: hedging, overclaiming, unsupported attribution, self-critical
   statements.
7. Rhythm and polish.

Do not start by swapping vocabulary while leaving the structure unchanged.

## C2. Paragraph workflow

1. State the paragraph's purpose in one sentence. If you cannot, it does too
   many things.
2. Mark the required facts, required conditions, supporting details, and
   optional details.
3. Put the main idea early.
4. Split overloaded sentences before changing words.
4a. Check that each subject can do what its verb says (B19).
5. Replace coined phrases, abstract nouns, and pretentious words (B4–B6).
6. Check that every term and symbol is defined and used consistently (B7–B8).
7. Check confidence (B10–B11).
8. Read three consecutive sentences for rhythm.
9. Verify that causality, scope, magnitude, experimental setting, and model
   behavior are unchanged. Check against code or data when available.

## C3. Sentence test

1. Is the subject clear immediately?
2. Is the main verb clear, and can this subject really do, or undergo, what
   the verb says?
3. Does the sentence contain more than one major logical relation?
4. Are more than three modifiers stacked before one noun?
5. Does it contain a coined phrase, a metaphorical verb, or a word with a
   misleading dominant meaning?
6. Does it use an abstract noun where a physical quantity is meant?
7. Is every term and symbol already defined?
8. Does a "therefore" lack its premise?
9. Are there unnecessary qualifiers, or is a clear result hedged?
10. Does it claim more than the evidence shows?
11. Would a researcher from a neighboring field understand it on the first
    read?

If questions 3–10 reveal several problems, rewrite the sentence.

## C4. Whole-manuscript audit

- Search for red-flag words: causal, exogenous, endogenous, credit, prices,
  values (as a verb), relief, pressure, commitment, incumbent, residual,
  admissible, leverage, facilitate, notably, significantly, may potentially,
  confirms, drives.
- List every defined term and symbol; check first use, single meaning, and
  consistent naming across abstract, introduction, body, captions, tables, and
  algorithm.
- Check baseline and method names in text, tables, and figure legends.
- Check that every theorem statement includes its conditions and every proof
  is written step by step.
- Check that every number in the text matches the tables.

## C5. LaTeX and layout check

After editing a LaTeX manuscript:

1. Recompile and confirm that there are no errors or undefined references.
2. Check the page count against the venue limit.
3. Look at the rendered pages that changed. Rephrase lines that are visibly
   stretched or end with an orphaned symbol.
4. If the project keeps a translation or comparison document, resynchronize it.

## C6. Final checklist

- No technical meaning, number, citation, or equation changed unintentionally.
- Every condition needed by a claim is stated.
- Every new term, abbreviation, and symbol is defined at first use, with one
  name and one meaning throughout.
- No coined phrases, metaphorical verbs, abstract nouns for quantities, or
  pretentious vocabulary remain.
- No stack of more than three modifiers in titles, names, or headings.
- Every subject can perform, or undergo, what its verb says; methods are
  compared with methods; short accurate names replace long descriptions.
- The experimental procedure is described as an overview before the details,
  and key scenario values appear in words.
- Proofs are step by step, with displayed equations and named justifications.
- Results are stated directly, findings first, with numbers.
- Claims are neither hedged nor overstated; statistical wording matches the
  intervals; no unsupported causal attribution.
- The manuscript supports its contributions; unfavorable findings were
  reported to the author rather than written into the text.
- Captions, tables, and the algorithm follow the same rules.
- The text still sounds academic, not conversational.

## C7. Final style target

The manuscript should sound like it was written by a technically competent
researcher who wants the reviewer to understand the work quickly. A good
revision makes the reader think "the method is technically sophisticated",
not "the sentence is technically sophisticated".
