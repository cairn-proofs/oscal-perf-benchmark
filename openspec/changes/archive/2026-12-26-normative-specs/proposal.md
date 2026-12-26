# Proposal

## Why

`BENCHMARK.md` holds the rules of the benchmark as one numbered document. The benchmark will get
more operations ([#1](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/1)). A rule in
that document has no stable identifier, so a result or an issue cannot cite it. The rules need a
normative form with permanent identifiers before the first tool implements them.

## What Changes

1. OpenSpec specs become the normative text of the benchmark, in five capabilities.
2. Each requirement and each scenario gets a permanent identifier. `openspec/spec-ids.yaml` records
   the prefixes.
3. `openspec/config.yaml` links the `cairn-spec-driven` preset, as the other cairn-proofs projects
   do. The preset holds the identifier rules.
4. `BENCHMARK.md` becomes a short guide that links to the specs. It states no rule of its own.
5. `README.md` names the specs as the normative text.
6. The benchmark gets the input `catalog-invalid-many`: the catalog with 324 faults, in JSON, XML
   and YAML. The two invalid inputs of draft 0.1 have one fault each. They cannot show the
   difference between a tool that stops at the first error and a tool that collects every error.

The operations, the other input files and the result schema stay as they are in draft 0.1. These
rules differ from the draft:

1. A sample must be a batch when one call takes less than 50 ms.
2. A call must not use a result of an earlier call.
3. The first call includes each call that prepares the tool.
4. The runtime and the compiler keep their default settings, and no build is tuned with the inputs.
5. The memory of a tool that defers work includes the values that it deferred.
6. A tool that can load only from a file path is unsupported.
7. The check of a load also counts props and links. The check of a resolution also counts the
   params, parts, props and links of the controls.
8. A rejection counts only when the valid document loads in the same format.
9. The three error modes have exact definitions, and rows with the mode `limit` do not compare.
10. Rows with a partial check compare only when the same checks are missing.
11. The runner can remove the links to other formats from a loaded profile.

The benchmark version stays 0.1.0, because no result exists that a change can affect.

## Capabilities

### New Capabilities

- `measurement`: how a runner times an operation and measures its memory, for every operation
- `inputs`: how the benchmark pins its inputs, derives invalid variants and gives expected values
- `results`: what a result file states, the error modes, and when two rows compare
- `load`: the timed region, the check and the failure case of loading a document
- `profile-resolution`: the timed region and the check of resolving a profile

### Modified Capabilities

None.

## Impact

1. New: five files in `openspec/specs/`, and `openspec/spec-ids.yaml`.
2. Changed: `openspec/config.yaml`, `BENCHMARK.md`, `README.md`, `inputs/inputs.json` and
   `scripts/inputs.py`.
3. Not changed: `schema/result.schema.json`.
4. A person who implements the benchmark reads Markdown files only. They do not need OpenSpec.
