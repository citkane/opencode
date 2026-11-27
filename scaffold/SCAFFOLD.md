# SCAFFOLD

The ETL data pipeline of the minimal reproduction: extract → transform → load, and the loop between them. The three
stages are its sub-domains; the load defines them — every stage exists to feed it.

## Purpose 

The foundation for a RELIABLE bug reproduction: a document + prompt that triggers the pre-PR byte-contract bug IN
All FORMS for observation. The face of a bug realization is a property of it, never the unit of study 
(a complex problem) - thus the reproduction is informed by patterns (fingerprints) that must be sourced from 
the opencode database. The ETL finds and extracts the bug manifestation occurrences from the database, and transforms 
it into structured data to be loaded into (read from) the production stage.

## Dependency loading

DATA is a common dependency and a bridge to PRODUCTION. DATA MUST be read first for all stages.

Dependencies relate to the current build state, and the corresponding stage file MUST be read with this document:
1) EXTRACTION
2) TRANSFORM
3) LOAD

All the MD files in this folder use analogous architectural terms. TERMS is a reference point to connect these
concepts to industry field specific technical terminolgy.

