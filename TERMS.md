# TERMS

A Domain Driven Design (DDD) hierarchical definition of important terms. Terms for a specific sub-domain apply only to
that level and its descendants, with associated narrowing of meaning in the descent.

TERMS has two parallel domain dialects which are interchangeable:
- The architectural domain (metaphoric) framing - analogies, eg. the scout, the director, the miner.
- The engineering domain (technical) definition - related to a professional field of application.

## Global

| term | definition | field |
|---|---|---|
| population | the set a measurement generalises over | DS |
| sample | a bounded draw from a population, over which a claim is made | DS |
| face | the face of a bug realization — how it evidences itself | |
| error face | the harness's error message (red in the TUI) | |
| confusion face | the model is confused: it churns, reasons, retries | |
| corruption face | the only evidence is corruption on the file | |
| trigger | the condition that initiates a state or process | CS |
| anchor | the stable point a lookup resolves to | |
| census | a complete count of a set | DS |
| audit | a check against a reference that establishes correctness | ENG |
| whole | the complete set, as opposed to a sample | DS |
| seed | the initial material from which something grows | |
| load | the stage that writes the final form into a store | ARCH |
| tier | a graded level in a sequence | |
| window | a bounded view over a larger stream | CS |
| trap | a mechanism that captures, or a hazard to avoid | |
| trace | the ordered record of a process's events | CS |
| noise | content that matches without meaning | ENG |
| pipeline | an ordered sequence of data-processing stages | ARCH |
| verification | a check that establishes the truth of a claim against a reference | ENG |
| promotion | the operation that makes a provisional item permanent — the generalization narrowed to its instances | |
| tree | a database schema where every row has a parent-child relationship | DB |
| forest | a database schema that has a set of trees | DB |
| DAG | directed acyclic graph — a forest with full reachability | DB |

## Governance (Global)

| term | definition | field |
|---|---|---|
| load-bearing | a detail that carries the implementation itself — a deletion of it changes the domain's behaviour | ENG |
| meta | a concept about the subject, not load-bearing to the subject itself | CS |
| user | the human that is steering the model | |
| model | the LLM that runs in the harness — a provider's model, selected for the session | ML |
| agent | the model as implemented in the harness — a named assistant running as the primary agent of a session, the top-level context scope | ML |
| subagent | an agent that runs only in a child session, deployed by the model — a fresh, limited context scope; it reports back to the parent | ML |
| N tag | the sample-size tag of an interim number — the claim's N | STAT |
| hypothesis | the unverified epistemic status of a claim — a reasoned conjecture | ML |

## Scaffold (domain)

| term | definition | field |
|---|---|---|
| source | the system from which the pipeline draws its raw material | ARCH |
| extract | the drawing of raw material from the source — the pipeline's first stage | ARCH |
| transform | the conversion of drawn material into the load's form — the pipeline's middle stage | ARCH |
| batch | a full reprocessing of the available data, as opposed to an increment | DS |
| ETL | extract–transform–load: a batch pipeline architecture | DS |
| query | the request for the items of a set that satisfy a condition | DS |
| relevance feedback | the refinement of a query by the judgment of its own results, passed into the next query | IR |
| convergence | the point at which successive passes of an iterative process stop changing the output | ML |
| retrieval | the selection of the items of a source by a query | IR |
| retriever | the mechanism that performs the retrieval | IR |
| scan | the retrieval strategy that tests every item of a set — the unindexed strategy | CS |
| pre-filter | the cheap selection that runs before the expensive judgment | DS |
| pattern | a rule that an item is tested against — the matching unit of a query | IR |
| candidate set | the items a test has flagged, prior to judgment | ML |
| diff | the difference between two successive measurements of the same quantity | CS |
| generalization | the replacement of specific instances by a rule that covers them | ML |
| pruning | the removal of low-value items from a set | ML |
| label | the value a judgment assigns to an item | ML |
| annotation | the assignment of labels to the items of a batch | ML |
| annotator | the judge that performs the annotation | ML |
| stratified sampling | a sampling in which the population is divided into strata and each stratum is drawn | STAT |

### Extraction (sub domain)

| term | definition | field |
|---|---|---|
| wildcard | a generalised clue, specialized to its instances by promotion | CS |
| census | the mine's complete count — the reference of a re-mine's diff | DS |
| signal | a positive label — a match | ENG |
| noise | a negative label — a match without signal | ENG |

## Data (domain)

| term | definition | field |
|---|---|---|
| root | a node with no parent — the origin of a derivation line | DB |
| leaf | a node (or a leaf external symbol) with no children — the head of a derivation line | DB |
| branch | a root → leaf derivation path | DB |
| tree | the set of nodes reachable from a root | DB |
| ancestor | the transitive parents — what a node is built on; never flagged by a step-back | DB |
| descendant | the transitive children — what is built on a node; the set a step-back flags stale | DB |

## Production (domain)

| term | definition | field |
|---|---|---|
| the deliverable | the minimal form of the reproduction — the required artifacts | |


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

