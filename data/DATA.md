# DATA — the database API

## The database

`data.sqlite` (this directory, untracked, created at genesis).
The DB schema is a tree (a forest / DAG) with a closure table.

## The schema

DATA owns the union of every domain's state. 

### The stale/pointer graph (whole-system mechanism)

The re-derivation safety property, whole-system: the reasoning↔fact dependency is explicit data, so a step-back's
affected whole is computed by traversal, not recollected. It is not a single domain's mechanism — every domain exercises
it.

#### The decision registry (the UID node table)


#### The pointer edge table (the interdependency map)


#### The stale rule, the read, the traversal, the step-back


### Incidents


| column | what it is |
|---|---|

### Extraction

#### [section]

| column | what it is |
|---|---|


### Transform

#### [section]

| column | what it is |
|---|---|

### Load

#### [section]

| column | what it is |
|---|---|

### Production

#### [section]

| column | what it is |
|---|---|
