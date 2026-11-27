# TERMS

## Global

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| population | | the set a measurement generalises over | DS | BUG, EXTRACTION, PRODUCTION |
| sample | 24 | a bounded draw from a population, over which a claim is made | DS | EXTRACTION, DATA, PRODUCTION |
| face | 3 | the observable character of an outcome; a projection, not a level | | BUG, AGENTS |
| trigger | 27 | the condition that initiates a state or process | CS | PRODUCTION |
| anchor | | the stable point a lookup resolves to | | LOAD, PRODUCTION |
| census | | a complete count of a set | DS | EXTRACTION, DATA, TAXONOMY |
| audit | | a check against a reference that establishes correctness | ENG | PRODUCTION, INCIDENTS |
| whole | | the complete set, as opposed to a sample | DS | PRODUCTION, EXTRACTION |
| seed | 23 | the initial material from which something grows | | EXTRACTION |
| load | | the stage that writes the final form into a store | ARCH | SCAFFOLD, LOAD, PRODUCTION |
| tier | 15 | a graded level in a sequence | | BUG, EXTRACTION |
| window | | a bounded view over a larger stream | CS | DATA |
| trap | | a mechanism that captures, or a hazard to avoid | | PRODUCTION, EXTRACTION |
| trace | | the ordered record of a process's events — in the pipeline, one realization's harness events (user turn → reasoning → edit event → tail); the unit of the source, queryable, portable, durable | CS | PRODUCTION, EXTRACTION, TRANSFORM, LOAD |
| noise | | content that matches without meaning | ENG | EXTRACTION, DATA |
| pipeline | | an ordered sequence of data-processing stages | ARCH | SCAFFOLD |
| verification | | a check that establishes the truth of a claim against a reference | ENG | EXTRACTION, PRODUCTION |
| promotion | 29 | the operation that makes a provisional item permanent — the specialization of a generalization to its instances | | EXTRACTION, TAXONOMY |

## Governance

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| load-bearing | | a detail that carries the implementation itself — a deletion of it changes the domain's behaviour | ENG | AGENTS |
| meta | | a concept about the subject, not load-bearing to the subject itself | CS | AGENTS |
| user | | the human that is steering the model | | — |
| model | | the LLM that runs in the harness — a provider's model, selected for the session | ML | inbuilt |
| agent | | the model as implemented in the harness — a named assistant profile (a system prompt, a model, permissions) running as the primary agent of a session, the top-level context scope | ML | inbuilt |
| subagent | | an agent that runs only in a child session, deployed by the model — a fresh, limited context scope; it reports back to the parent | ML | inbuilt |
| N tag | | the sample-size tag of an interim number — the claim's N | STAT | PRODUCTION, EXTRACTION |
| part-check / whole-verdict | | the two licenses of a claim — a part-check licenses a part-scope claim (N-tagged); a whole-verdict requires the whole | | PRODUCTION, EXTRACTION, INCIDENTS |
| whole-check | | a check whose scope is the whole, as opposed to a window | | PRODUCTION, EXTRACTION, INCIDENTS |
| window-scope / whole-scope | | the two scopes of a number — window-scope speaks to the window it was taken over; whole-scope speaks to the whole | | PRODUCTION, EXTRACTION |
| population claim / run fact | | the two kinds of claim — a population claim needs the whole population; a run fact is an N=1 instance | | PRODUCTION, EXTRACTION |
| verified / unverified | | the two claim statuses — verified: actually checked; unverified: conjectured, and left readable as such | | PRODUCTION |
| judgment | | a kind of verification — a reasoned confirmation, as opposed to a mechanical check | | PRODUCTION, INCIDENTS |
| verdict | | a recorded judgment — the standing conclusion | | PRODUCTION, INCIDENTS |
| hypothesis | | the unverified epistemic status of a claim — a reasoned conjecture, iterated to true or dismissed; its acceptance makes it a fact | ML | PRODUCTION, EXTRACTION |
| open call | | a decision held open in the document — a TBD | | SCAFFOLD, LOAD |

## Scaffold

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| source | | the system from which the pipeline draws its raw material | ARCH | SCAFFOLD, DATA |
| extract | | the drawing of raw material from the source — the pipeline's first stage | ARCH | SCAFFOLD, EXTRACTION |
| transform | | the conversion of drawn material into the load's form — the pipeline's middle stage | ARCH | SCAFFOLD, TRANSFORM |
| batch | | a full reprocessing of the available data, as opposed to an increment | DS | EXTRACTION, DATA |
| ETL | | extract–transform–load: a batch pipeline architecture — drawn from a source, converted into the load's form, written into a store | DS | SCAFFOLD, DATA |
| query | | the request for the items of a set that satisfy a condition | DS | EXTRACTION, LOAD |
| relevance feedback | | the refinement of a query by the judgment of its own results, passed into the next query | IR | SCAFFOLD, EXTRACTION |
| active learning | 25 | a learning in which the learner (model) selects the next items to label, by querying an oracle | ML | EXTRACTION |
| convergence | | the point at which successive passes of an iterative process stop changing the output | ML | EXTRACTION |
| a loop | | a bounded, self-feeding cycle of relevance feedback; settles at convergence | | SCAFFOLD, EXTRACTION |
| director | 21 | the sole decision-maker of a loop — the place where the evaluative, reasoned judgment happens; nothing else in the loop decides — the analyst | | EXTRACTION |
| retrieval | | the selection of the items of a source by a query | IR | EXTRACTION, DATA |
| retriever | | the mechanism that performs the retrieval | IR | EXTRACTION, DATA |
| scan | | the retrieval strategy that tests every item of a set — the unindexed strategy | CS | EXTRACTION, DATA |
| pre-filter | | the cheap selection that runs before the expensive judgment — discarded when the load is robust | DS | EXTRACTION, PRODUCTION |
| pattern | | a rule that an item is tested against — the matching unit of a query | IR | EXTRACTION, DATA |
| mining | 22 | the discovery of patterns in data — as opposed to a selection by known patterns (retrieval) | DS | EXTRACTION, DATA |
| candidate set | | the items a test has flagged, prior to judgment | ML | EXTRACTION, DATA |
| diff | | the difference between two successive measurements of the same quantity | CS | EXTRACTION, DATA |
| generalization | | the replacement of specific instances by a rule that covers them | ML | EXTRACTION |
| specialization | | the replacement of a covering rule by a specific instance | ML | EXTRACTION |
| pruning | | the removal of low-value items from a set | ML | EXTRACTION, DATA |
| label | | the value a judgment assigns to an item | ML | EXTRACTION, DATA |
| annotation | | the assignment of labels to the items of a batch | ML | EXTRACTION, DATA |
| annotator | | the judge that performs the annotation | ML | EXTRACTION |
| stratified sampling | | a sampling in which the population is divided into strata and each stratum is drawn | STAT | EXTRACTION, DATA |
| false positive | | a positive result that is not a true positive | STAT | EXTRACTION, DATA |
| ground truth | | the verified set of values, against which a claim is checked | ML | EXTRACTION, DATA, PRODUCTION |
| granularity | | the level of detail of one row of a table — what one row is about | DS | LOAD |
| fact table | | the table of measured events, at one granularity | DS | LOAD, DATA |
| foreign key | | the column whose value is the identity of a row in another table | DB | LOAD, DATA |
| join | | the combination of the rows of two tables on a common key | DB | TRANSFORM, LOAD |
| indirection | | a reference that stands in for the thing referenced | CS | EXTRACTION, DATA |

### Extraction

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| the loop | | extraction's loop — a loop of relevance feedback: the annotations refine the retrieval query, the refined query re-selects the candidate set | | EXTRACTION |
| part | 13 | the unit of annotation — a line of model text in the source | | EXTRACTION, DATA |
| clue | 12, 15, 23 | a named bundle of one or more patterns | | EXTRACTION, DATA |
| the clue net | 23 | the loop's retrieval query — the active set of clues | | EXTRACTION, DATA |
| director | 21 | extraction's director — the sole intermediary between the annotator and the net | | EXTRACTION |
| scout | | a subagent that performs the loop's annotation — part-scope, N-tagged | | EXTRACTION |
| miner | | a retriever that uses the scan strategy with the clue net; computes the match | | EXTRACTION, DATA |
| wildcard | | a generalised clue — a generalization, specialized to its instances by the promotion | CS | EXTRACTION |
| the mine | 22, 23 | the extract's retrieval pass — a scan of the source with the clue net; the re-mine is a batch rescan | | EXTRACTION, DATA |
| candidate body | | the mine's candidate set — the parts that carry one or more clue matches | | EXTRACTION, DATA |
| census | | the mine's complete count — the reference of the re-mine's diff | DS | EXTRACTION, DATA |
| context | 28 | the part's mechanical surroundings — what preceded it, what followed, and the outcome | | EXTRACTION, DATA |
| the field | | the loop's labelling batch — a sample of the candidate body, each part with its clue stats and context | | EXTRACTION, DATA |
| sample | 24 | an element of the field — one part with its clue stats and context; the field is the draw, this is an element of it | DS | EXTRACTION, DATA |
| the hinge | | the field's indirection — the mapping from the field's keys to the source's pointers | | EXTRACTION, DATA |
| signal | | a positive label — the bug's pattern occurring in the part's own reasoning | ENG | EXTRACTION, DATA |
| noise | | a negative label — a match without signal: the net's false positive | ENG | EXTRACTION, DATA |
| label | 26 | the annotator's free-form classification of the kind of noise a match is — an unbounded set | ML | EXTRACTION, DATA |
| the report | | the annotation of the field, complete | | EXTRACTION, DATA |
| report row | | the report's unit — one examined part with its classification and the annotator's verdict | | EXTRACTION, DATA |
| note | 26 | the report's prose — the annotator's and director's free-form sections | | EXTRACTION, DATA |
| meta | | the annotation's meta guardrail — the part under judgment may itself discuss the match; the judgment targets the part's own reasoning | CS | EXTRACTION |
| mandate | | the director's hypothesis per field — the annotation guideline | | EXTRACTION, TRANSFORM, DATA |
| dispatch | 31 | the director's tasking of the scout — the prompt the director sends the scout | | EXTRACTION |

### Transformation

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| transform | | the stage that converts the validated annotations into the load's form — the one point where natural language is compiled to data | ARCH | SCAFFOLD, TRANSFORM |
| trace DB | | the pipeline's source — the harness's own trace store: holds every trace, indexes none | | DATA, EXTRACTION, PRODUCTION |
| verification | | the director's adjudication — the check of the marked rows against the source (the whole); the accept admits the row to the ground-truth set | ENG | EXTRACTION, PRODUCTION, DATA |
| class authorship | | the ownership of the canonical class set (the codebook) — an open call | | LOAD |

### Load

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| load | | the stage that writes the final form into the store — the instance table (the fact table) | ARCH | SCAFFOLD, LOAD, PRODUCTION |
| instances | | the validated rows — the load's population; the durable artifact; the ground-truth set | | LOAD, DATA |
| face | 3 | the fact table's label — derived, never the query's key | | BUG, LOAD, DATA, EXTRACTION |
| task shape | | the shape of the user's task — one dimension of the load's grouping | | LOAD, EXTRACTION |
| class | | the fact table's grouping key — task shape × pattern; a narrowing of a director mandate; the query's key | | LOAD, EXTRACTION, DATA |
| anchor | | the row's foreign key into the source — the realization's anchor part / edit event | | LOAD |
| fact | | the accepted row is the fact — the annotation stays a hypothesis | | PRODUCTION, EXTRACTION, DATA |
| fact base | | the pipeline's store — the fact table and the candidate census | | PRODUCTION, DATA |
| database API | | the read interface of the fact base — returns statistics, never bytes | CS | PRODUCTION, DATA |
| data population | | the pipeline's durable dataset — as opposed to the transient annotation | DS | EXTRACTION, PRODUCTION |
| row grain | 14 | the fact table's granularity — an open call: a full trace per row, or an edit event per row with the trace by join | DS | LOAD |

## Production

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| reproduction | | the pipeline's product — the document + prompt that triggers the bug in any form; "the reproduction already exists in the trace DB as traces" | | SCAFFOLD, PRODUCTION |
| the deliverable | | the minimal form of the reproduction — the required artifact | | PRODUCTION |
| fixture document | | the reproduction's document — built from the sent old / new (the load's columns), not hand-authored | | PRODUCTION |
| corpus | | the collection of reproductions — "the scout's clues are not the reproduction — they are the disposable pre-filter" | DS | PRODUCTION, SCAFFOLD |

## Consumption

| term | tbc | definition | field | hinge |
|---|---|---|---|---|
| the PR | | the fix (post-PR) — consumes the reproduction; the deliverable is its requirement | | AGENTS, PRODUCTION |
| the run | | a single execution of the reproduction on the host — a controlled trial whose record is already complete: measurement is a post-hoc extraction | | PRODUCTION, AGENTS |
| byte audit | | the run's verification — the file bytes checked after the edit lands; the audit of a failure that raises no error | ENG | PRODUCTION, INCIDENTS |

## field key

| field | industry |
|---|---|
| ARCH | software architecture |
| CS | computer science |
| DB | databases |
| DS | data science / data engineering |
| ENG | engineering (QA, signal) |
| IR | information retrieval |
| MATH | mathematics (graph theory) |
| ML | machine learning |
| STAT | statistics |

## TBC

| # | unit | the misfit / the question |
|---|---|---|
| 3 | the face | the value set drifts — the bug's {error, corruption, concealed}, verify.py's {error, corruption}, LOAD's {error, corruption, clean}; concealed has no representable value in the load. The "face axis" citation (EXTRACTION → PRODUCTION, for a triple PRODUCTION does not carry) is dangling. The query interface also drifts — LOAD's key is (class × face) yet the Load row calls face "never the query's key". |
| 4 | the per-part test | "content-only: what the part says, NOT where it came from" binds two actors (the miner's standing / the scout's judgment) and reads as one rule. One rule or two? |
| 5 | the executable inverse | declared in no document of the load set; its anchor is voices.ts — a post-PR site — while the domain points only to the pre-PR branch. |
| 6 | rptr | cryptic (the rendered after-colon counts, the M1 verification). Needs a real term. |
| 8 | the subject | used in PRODUCTION (the model performing the decode); declared nowhere — Governance's model / agent may already cover it. Declare, or retire. |
| 9 | confusion | used in AGENTS (the incident's corruption-face signal) and EXTRACTION (the corruption proof); declared in neither. One term or two? |
| 10 | span | used in PRODUCTION (the sent span); declared nowhere; the old producer-consumer sense is in no document. One declaration, or a disambiguation? |
| 11 | the two stores | exists only as a pair of table names (session_part / session_message) — the source's two model-text stores, split by time; a concept with no name of its own, defined in full by DATA. Name it, or let DATA carry it. |
| 12 | clue (declared vs implemented) | declared "a named bundle of one or more patterns" but implemented as a case-insensitive regex — a `.` is a wildcard; findall sums across a clue's patterns. |
| 13 | part (declared vs implemented) | declared "a line of model text" but the miner's part is one model text block (windowed). |
| 14 | row grain | the implemented grain (one row per scout-marked part) matches neither open call — the full-trace row, or the edit-event row with the trace by join. |
| 15 | the clue's tiers (core/broad/wild) | the semantics are undeclared — what each tier does, or does not affect. (The matcher's tiers — exact / typographic / trailing — are defined in BUG.) |
| 21 | the director | EXTRACTION's first person ("the decision is mine", "I decide on the report") marks the director as the architect — the user. The inbuilt "agent" is a model profile; if the director is the user, that term does not apply. Is the director the user, or an agent? |
| 22 | the mine vs mining vs SNIFF | the scope calls its scan "the mine"; in the industry, mining = the discovery of unknown patterns. The scope's discovery — SNIFF (new clues from every report) — is unnamed. Reserve "mining" for SNIFF, and name the scan a retrieval? |
| 23 | the scope's metaphor names | net (the retrieval query), clue (a bundle of patterns), seed (a generalization), mine (a scan): scope names on established terms. Rename in the apply-globally pass, or keep as the scope's dialect? |
| 24 | sample | two senses in the load set: the draw (the field = "a sample of the candidate body") and the element (the field's unit; DATA's "per-sample" context). The Global declares the draw; the Extraction row uses the name for the element. One term or two (sample / element)? |
| 25 | active learning | the scope uses "active learning" to mean its self-feeding relevance feedback (the query refined by its own results); the industry sense — the learner selecting which items to label next, by querying an oracle — is never run. One word, two mechanisms: rename, or re-key to relevance feedback. |
| 26 | note | carries weight (a real section of the report — the free-form prose of the annotator and director) but is the wrong term. Needs a real term. |
| 27 | trigger | a core concept — the study exists to trigger the bug to get the reproduction — but "trigger" may be the wrong term for it. The bug's trigger is declared in BUG; the Global row is the general sense. Keep, or rename? |
| 28 | context | the part's mechanical surroundings carries weight in the implementation, but "context" is a common word. Needs a field term. |
| 29 | promotion | a form of narrowing — the generalization narrowed to its instances (the permanence act); "specialization" is already declared in Scaffold. Needs a field term. |
| 31 | dispatch | a metaphor (the director dispatches the scout) for the prompt sent to the annotator. Needs a field term. |
