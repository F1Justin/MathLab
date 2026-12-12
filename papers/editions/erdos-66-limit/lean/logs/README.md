# Build records

[Build](build.log) contains the complete Lake output from a clean project build,
including the theorem types and all 18 axiom reports. [Dependencies](dependencies.log)
records the nine fresh Git checkouts and the Mathlib cache operation. Some cache
files were already available. The progress display retains its carriage returns.

The first line in each file converts the launch timestamp to UTC. The original
UTC clock readings, version numbers, commit identifiers and exit status are
preserved. The Lean version banner omits its platform triple. Host and account
identifiers, launcher commands, transport details, local paths, resource settings,
machine statistics and wrapper fingerprints are excluded from these public copies.
The private captures are unchanged.
