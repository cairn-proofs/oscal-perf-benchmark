# Design

## Context

See [Why](proposal.md#why). The benchmark measures performance. Whether a tool writes correct OSCAL
is the subject of `oscal-bindings-specs`.

The serializers of the TypeScript and Go bindings indent unless the caller asks for the compact form.
Rust writes compact JSON only.

## Goals / Non-Goals

**Goals:**

1. A reader can see what each tool wrote, and no property of the output stops a time.

**Non-Goals:**

1. A second row for indented output.
2. Models other than the catalog.

## Decisions

1. **Ask for compact output** where the tool offers it (decision 1 of
   [#6](https://github.com/cairn-proofs/oscal-perf-benchmark/issues/6)). A second row for each style is
   the alternative. It doubles the rows.
2. **Describe the output, do not judge it.** Counts, the identifier hash and the form support a
   reader. MEAS-002 still has its check: the call gives output.
3. **A parser that is not the tool.** The description then does not depend on the reader of the tool.
4. **The form decides which rows compare** (SRZ-009), as `checks` does. Compact and indented output are
   different work.
5. **YAML in block style.** Block and flow output are different work.
6. **Declare the checks** (decision 3 of #6) with the existing `checks` object, so that RSLT-008
   compares it with no new rule.
7. **No memory values.** The process peak includes the load, which is larger than the
   serialization.
8. **The version stays `0.2.0`.** The change moves no result of an existing row. `benchmarkCommit`
   separates rows of different commits.

## Risks / Trade-offs

1. A tool that writes too little gets a short time. → `outputBytes` and `outputCounts` show it next to
   the time. No rule stops the comparison.
2. An XML tool whose object model keeps the indentation of the input writes it back. → `outputForm`
   is `indented`, and the row does not compare with compact rows.
3. The benchmark has no memory value for serialization. → Times and `outputBytes` stay.
