# TERMS

A Domain Driven Design (DDD) hierarchical definition of terms used throughout this domain. Terms specified for a 
specific sub-domain apply only to that level and its descendants, with associated narrowing of meaning in the descent.

TERMS has two parallel domain dialects which are interchangeable:
- The architectural domain (metaphoric) framing - analogies, eg. the scout, the director, the miner.
- The engineering domain (technical) definition - related to a professional field of application.

## Global

| term | tbc | definition | field |
|---|---|---|---|
| population | | the set a measurement generalises over | DS |
| sample | | a bounded draw from a population, over which a claim is made | DS |
| face | | the face of a realization — how it evidences itself | |
| error face | | the harness's error message (red in the TUI) | |
| confusion face | | the model is confused: it churns, reasons, retries, and resolves via shell | |
| corruption face | | the only evidence is corruption on the file | |
| trigger | 27 | the condition that initiates a state or process | CS |
| anchor | | the stable point a lookup resolves to | |
| census | | a complete count of a set | DS |
| audit | | a check against a reference that establishes correctness | ENG |
| whole | | the complete set, as opposed to a sample | DS |
| seed | | the initial material from which something grows | |
| load | | the stage that writes the final form into a store | ARCH |
| tier | | a graded level in a sequence | |
| window | | a bounded view over a larger stream | CS |
| trap | | a mechanism that captures, or a hazard to avoid | |
| trace | | the ordered record of a process's events — in the pipeline, one realization's harness events (user turn → reasoning → edit event → tail); the unit of the source, queryable, portable, durable | CS |
| noise | | content that matches without meaning | ENG |
| pipeline | | an ordered sequence of data-processing stages | ARCH |
| verification | | a check that establishes the truth of a claim against a reference | ENG |
| promotion | | the operation that makes a provisional item permanent — the generalization narrowed to its instances, earned by recurrence (the codes, the literal clues) | |
| tree | | a database schema where every row has a parent-child relationship | DB |
| forest | | a database schema that has a set of trees | DB |
| DAG | | directed acyclic graph — a forest with full reachability | DB |

## Governance (Global)

| term | tbc | definition | field |
|---|---|---|---|
| load-bearing | | a detail that carries the implementation itself — a deletion of it changes the domain's behaviour | ENG |
| meta | | a concept about the subject, not load-bearing to the subject itself | CS |
| user | | the human that is steering the model | |
| model | | the LLM that runs in the harness — a provider's model, selected for the session | ML |
| agent | | the model as implemented in the harness — a named assistant profile (a system prompt, a model, permissions) running as the primary agent of a session, the top-level context scope | ML |
| subagent | | an agent that runs only in a child session, deployed by the model — a fresh, limited context scope; it reports back to the parent | ML |
| N tag | | the sample-size tag of an interim number — the claim's N | STAT |
| part-check / whole-verdict | | the two licenses of a claim — a part-check licenses a part-scope claim (N-tagged); a whole-verdict requires the whole | |
| whole-check | | a check whose scope is the whole, as opposed to a window | |
| window-scope / whole-scope | | the two scopes of a number — window-scope speaks to the window it was taken over; whole-scope speaks to the whole | |
| population claim / run fact | | the two kinds of claim — a population claim needs the whole population; a run fact is an N=1 instance | |
| verified / unverified | | the two claim statuses — verified: actually checked; unverified: conjectured, and left readable as such | |
| judgment | | a kind of verification — a reasoned confirmation, as opposed to a mechanical check | |
| verdict | | a recorded judgment — the standing conclusion | |
| hypothesis | | the unverified epistemic status of a claim — a reasoned conjecture, iterated to true or dismissed; its acceptance makes it a fact | ML |
| open call | | a decision held open in the document — a TBD | |

## Scaffold (domain)

| term | tbc | definition | field |
|---|---|---|---|
| source | | the system from which the pipeline draws its raw material | ARCH |
| extract | | the drawing of raw material from the source — the pipeline's first stage | ARCH |
| transform | | the conversion of drawn material into the load's form — the pipeline's middle stage | ARCH |
| batch | | a full reprocessing of the available data, as opposed to an increment | DS |
| ETL | | extract–transform–load: a batch pipeline architecture — drawn from a source, converted into the load's form, written into a store | DS |
| query | | the request for the items of a set that satisfy a condition | DS |
| relevance feedback | | the refinement of a query by the judgment of its own results, passed into the next query | IR |
| convergence | | the point at which successive passes of an iterative process stop changing the output | ML |
| a loop | | a bounded, self-feeding cycle of relevance feedback; settles at convergence | |
| director | | the sole decision-maker of a loop — the place where the evaluative, reasoned judgment happens; nothing else in the loop decides — the analyst | |
| retrieval | | the selection of the items of a source by a query | IR |
| retriever | | the mechanism that performs the retrieval | IR |
| scan | | the retrieval strategy that tests every item of a set — the unindexed strategy | CS |
| pre-filter | | the cheap selection that runs before the expensive judgment — discarded when the load is robust | DS |
| pattern | | a rule that an item is tested against — the matching unit of a query | IR |
| candidate set | | the items a test has flagged, prior to judgment | ML |
| diff | | the difference between two successive measurements of the same quantity | CS |
| generalization | | the replacement of specific instances by a rule that covers them | ML |
| pruning | | the removal of low-value items from a set | ML |
| label | | the value a judgment assigns to an item | ML |
| annotation | | the assignment of labels to the items of a batch | ML |
| annotator | | the judge that performs the annotation | ML |
| stratified sampling | | a sampling in which the population is divided into strata and each stratum is drawn | STAT |
| false positive | | a positive result that is not a true positive | STAT |
| ground truth | | the verified set of values, against which a claim is checked | ML |
| granularity | | the level of detail of one row of a table — what one row is about | DS |
| fact table | | the table of measured events, at one granularity | DS |
| foreign key | | the column whose value is the identity of a row in another table | DB |
| join | | the combination of the rows of two tables on a common key | DB |
| indirection | | a reference that stands in for the thing referenced | CS |

### Extraction (sub domain)

| term | tbc | definition | field |
|---|---|---|---|
| the loop | | extraction's loop — a loop of relevance feedback: the annotations refine the retrieval query, the refined query re-selects the candidate set | |
| part | | the unit of annotation — one model-generated text (reasoning or visible; the whole block, both stores) | |
| clue | | a named bundle of one or more patterns (a group, a tier — core / broad / wild; the net's curation grade, not a matching input); each pattern is a case-insensitive regex, the part's count the sum of the findalls over the bundle | |
| the clue net | | the loop's retrieval query — the active set of clues | |
| director | | extraction's director — the agent; the sole intermediary between the annotator and the net | |
| scout | | a subagent that performs the loop's annotation — part-scope, N-tagged | |
| miner | | a retriever that uses the scan strategy with the clue net; computes the match | |
| wildcard | | a generalised clue — a generalization, specialized to its instances by the promotion | CS |
| the mine | | the extract's retrieval pass — a scan of the source with the clue net; the re-mine is a batch rescan (the industry's "mining" — the discovery of unknown patterns — is SNIFF here) | |
| candidate body | | the mine's candidate set — the parts that carry one or more clue matches | |
| census | | the mine's complete count — the reference of the re-mine's diff | DS |
| context | | the part's mechanical surroundings — what preceded it, what followed, and the outcome | |
| the field | | the loop's labelling batch — a sample of the candidate body, each part with its clue stats and context | |
| sample | | an element of the field — one part with its clue stats and context; the field is the draw, this is an element of it | DS |
| the hinge | | the field's indirection — the mapping from the field's keys to the source's pointers | |
| signal | | a positive label — the bug's pattern occurring in the part's own reasoning | ENG |
| noise | | a negative label — a match without signal: the net's false positive | ENG |
| label | | the annotator's free-form classification of the kind of noise a match is — an unbounded set | ML |
| the report | | the annotation of the field, complete | |
| report row | | the report's unit — one examined part with its classification and the annotator's verdict | |
| note | | the report's prose — the annotator's and director's free-form sections | |
| meta | | the annotation's meta guardrail — the part under judgment may itself discuss the match; the judgment targets the part's own reasoning | CS |
| mandate | | the director's hypothesis per field — the annotation guideline | |
| dispatch | | the director's tasking of the scout — the prompt the director sends the scout | |

### Transformation (sub domain)

| term | tbc | definition | field |
|---|---|---|---|
| transform | | the stage that converts the validated annotations into the load's form — the one point where natural language is compiled to data | ARCH |
| trace DB | | the pipeline's source — the harness's own trace store: holds every trace, indexes none | |
| verification | | the director's adjudication — the check of the marked rows against the source (the whole); the accept admits the row to the ground-truth set | ENG |
| class authorship | | the ownership of the canonical class set (the codebook) — an open call | |

### Load (sub domain)

| term | tbc | definition | field |
|---|---|---|---|
| load | | the stage that writes the final form into the store — the instance table (the fact table) | ARCH |
| instances | | the validated rows — the load's population; the durable artifact; the ground-truth set | |
| face | | the fact table's label — the trace-observable faces (error / confusion) + clean (no face); corruption is not a load value — its evidence is the file, proven only by INCIDENT | |
| task shape | | the shape of the user's task — one dimension of the load's grouping | |
| class | | the fact table's grouping key — task shape × pattern; a narrowing of a director mandate; the query's key | |
| anchor | | the row's foreign key into the source — the realization's anchor part / edit event | |
| fact | | the accepted row is the fact — the annotation stays a hypothesis | |
| fact base | | the pipeline's store — the fact table and the candidate census | |
| database API | | the read interface of the fact base — returns statistics, never bytes | CS |
| data population | | the pipeline's durable dataset — as opposed to the transient annotation | DS |
| row grain | 14 | the fact table's granularity — an open call: a full trace per row, or an edit event per row with the trace by join | DS |

## Production (domain)

| term | tbc | definition | field |
|---|---|---|---|
| reproduction | | the pipeline's product — the document + prompt that triggers the bug in any form; "the reproduction already exists in the trace DB as traces" | |
| the deliverable | | the minimal form of the reproduction — the required artifact | |
| fixture document | | the reproduction's document — built from the sent old / new (the load's columns), not hand-authored | |
| corpus | | the collection of reproductions — "the scout's clues are not the reproduction — they are the disposable pre-filter" | DS |

## Consumption (domain)

| term | tbc | definition | field |
|---|---|---|---|
| the PR | | the fix (post-PR) — consumes the reproduction; the deliverable is its requirement | |
| the run | | a single execution of the reproduction on the host — a controlled trial whose record is already complete: measurement is a post-hoc extraction | |
| byte audit | | the run's verification — the file bytes checked after the edit lands; the audit of a failure that raises no error | ENG |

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

