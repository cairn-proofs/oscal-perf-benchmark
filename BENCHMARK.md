# Benchmark, draft 0.1

"Must" marks a rule that a result has to follow to count. Everything else is advice.

## Contents

1. [Scope](#1-scope)
2. [Inputs](#2-inputs)
3. [Operations](#3-operations)
4. [What a tool declares](#4-what-a-tool-declares)
5. [How to measure](#5-how-to-measure)
6. [Results](#6-results)
7. [When two results compare](#7-when-two-results-compare)
8. [Not in this draft](#8-not-in-this-draft)

## 1. Scope

This draft has two operations, **load** and **resolve profile**, and one failure case, **a large document with one schema
error**. Each is optional. A tool runs the operations and the formats (JSON, XML, YAML) that it supports.

The benchmark measures a library in its own process. A command-line tool with no library API cannot take part yet.

## 2. Inputs

[`inputs/inputs.json`](inputs/inputs.json) lists each input. All come from `usnistgov/oscal-content` at one commit, and
use OSCAL 1.2.3.

| Input | Use |
|---|---|
| SP 800-53 rev5 catalog | Load, and the catalog of resolve profile |
| LOW, MODERATE, HIGH and PRIVACY baseline profiles | Resolve profile |
| Catalog with an early error, and with a late error | Load, failure case |

A run must use bytes with the listed SHA-256.

**The invalid catalogs.** Each differs from the valid catalog in one byte. It changes the `class` of one control from
`SP800-53` to `5P800-53`. The type of `class` is `token`, and a token cannot start with a digit. The early variant changes
the first control (`ac-1`), and the late variant changes the last one (`sr-12`). Nothing refers to the value, so this is the
only fault.

## 3. Operations

| Operation | Starts with | Ends with | Check |
|---|---|---|---|
| `load` | The bytes of the catalog in memory | The object model of the tool | The counts of the input list: groups, controls, params, parts and resources |
| `load-invalid` | The bytes of an invalid catalog in memory | The error, as the caller receives it | The tool rejects the document |
| `resolve-profile` | A profile that is already loaded, and the bytes of the catalog in memory | The resolved catalog, in the object model of the tool | The set of control identifiers of the input list |

1. **Load** includes every check that the normal load of the tool does. Many tools cannot separate parsing from
   validation, so the benchmark does not ask for it.
2. The input of a load must be bytes. A tool that takes only text decodes the bytes inside the timed region.
3. A tool that defers work must walk the whole document inside the timed region, and must set `lazy` to `true`. The walk
   computes the counts of the check.
4. **Resolve profile** includes the load of the catalog. The program must give the catalog bytes from memory, in the format
   of the row, for whichever link of the profile the tool follows. No file or network read is in the timed region.
5. When a tool lets the caller set the timestamp of the result, the program sets `2026-01-01T00:00:00Z`.
6. The check of `resolve-profile` compares sets, not order. The input list gives the number of controls and the SHA-256 of
   the identifiers: unique, sorted by code point, each followed by a line feed, in UTF-8.

## 4. What a tool declares

A tool that checks less does less work. Each result must declare:

1. **`checks`**: what the operation checks, each as `none`, `partial` or `full`.

   | Name | Meaning |
   |---|---|
   | `duplicateKeys` | Rejects an object that has a key twice. `not-applicable` for XML |
   | `structure` | Unknown, missing and repeated members, and value types |
   | `datatypes` | The patterns of the OSCAL datatypes, for example `token` and `uuid` |
   | `constraints` | The Metaschema constraints, for example `allowed-values` and `index-has-key` |

   For `partial`, the result says in `checksNote` what is missing. For `resolve-profile`, `checks` covers the catalog and
   the result together, and the note names a difference between the two.
2. **`errorMode`** (`load-invalid` only): `first` when the tool stops at the first error, `limit` when it stops at a number
   of errors, and `all` when it collects each one.

A tool that does not check datatypes accepts the invalid catalogs. It reports the outcome `check-failed` and no time.

## 5. How to measure

1. **Check first.** The program must run the operation once and check the outcome before it reports a time. When the check
   fails, the result holds no samples.
2. **One process for each row.** A row is one operation, input and format. Each row must run in a fresh process that holds
   no other OSCAL document, because live objects slow some garbage collectors.
3. **First call.** The first call of the operation in the process is reported as `firstCallMs`. It is not a sample. For
   `resolve-profile`, the load of the profile comes before it, so it is not a fully cold call.
4. **Warm-up.** After the first call, run the operation for at least 1 second and at least 3 times.
5. **Samples.** Take at least 10 samples. A sample is one call, or a batch of calls that takes at least 50 ms, divided by
   the size of the batch. Report every sample. The statistic is the median.
6. **Garbage collection.** Collect garbage before each sample, outside the timed region, when the runtime allows it. Leave
   the collector at its default settings during the sample.
7. **Serial.** Nothing else of the benchmark runs at the same time. A tool can use several threads, and says so in `threads`.
8. **Clock.** Use a monotonic clock.
9. **Release build.** Use the build that a user of the tool gets.
10. **Memory.** Measure it in a separate fresh process, with one call and no warm-up. Report the peak resident memory of
    the process, and its resident memory after the input is in memory and before the call. For `load-invalid`, keep the
    error alive until the peak is read. Heap counters of a runtime do not compare between languages, so the result has no
    field for them.

## 6. Results

A run writes one JSON file that conforms to [`schema/result.schema.json`](schema/result.schema.json). It holds the tool,
the runtime, the host and one entry for each row. A row that the tool cannot run has the outcome `unsupported`, or is left
out.

## 7. When two results compare

Two rows compare only when all of these are equal:

1. The benchmark version.
2. The host, with nothing else busy on it.
3. The operation, the input and the format.
4. `checks`, and `errorMode` for `load-invalid`.

When `checks` differ, a report can show both rows, but it must show the difference next to the times. It must not call one
tool faster.

A report must not combine rows into one score.

## 8. Not in this draft

These need a decision or an input first:

1. Serialization, and validation as an operation of its own.
2. Command-line tools, which need a row that includes process start.
3. Malformed documents, thousands of errors, constraint failures and a failed profile resolution.
4. Large documents of other models. NIST publishes no large system security plan, so one must be generated.
5. One shape at several sizes, to show how the cost grows.
6. A named set of constraints, so that `partial` checks can compare.
