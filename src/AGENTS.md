# Source code governanace

The `src` directory is arranged by DDD folder structure.
A `__init__.py` file contains the domains public facing API functions (declared in `<repo>/data/API.md`), and these
functions consume the highest level compositions provided by its children/siblings.

## Structure
Sibling files/directories are:
- sub-domain directories following the same pattern
- implementation files

Implementation files are structured as:
- A class for a key concept/grouping that uses the python name-mangling conventions to distinguish
  public/protected/private members. A class carries its own compositions from its units, and provides these to
  its consumers.
- An implementation file with composed functions above and helpers below.

## Tests
Highest order composed functions MUST be consumed by functional tests that cover all usage scenarios.
All compositions that are subsumed by parent compositions MAY NOT have tests.
All unit functions test MUST have a unit tests covering the happy path(s) AND failure.

### Mocks
Mocks provide the test harnessing, e.g.
- A database
- A mock directory location
- A mock user for scripted scenarios
- A mock agent (llm) for scripted scenarios
- Scripts for constructing/tearing down scenarios


