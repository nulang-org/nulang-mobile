# Core/Mobile ownership boundary (proposed)

Preserve [DR-001](https://github.com/nulang-org/nulang/blob/2f72f2c31e823a6785bb52fceeadfd6ff43e2cc3/docs/DECISIONS.md): native controls on mobile, no custom renderer. Preserve the [Core stabilization gate](https://github.com/nulang-org/nulang/issues/231) and [universal application integration order](https://github.com/nulang-org/nulang/issues/146).

## Core retains
Compiler, parser, type/effect/capability semantics, bytecode and artifact decoder, VM, interpreter-only feature graph, native embedding ABI and runtime-local ownership, compiler-derived client action authorization, canonical UI documents/messages, authoritative conformance fixtures and artifact compatibility metadata. Mobile must never export arbitrary function lookup or bypass capability checks. No Mobile dependency from Core.

## Mobile owns after qualification
SwiftUI and Compose native control adapters, platform lifecycle and navigation, permission mediation, platform host bridges, SDK distribution wrappers, native packaging scripts, application scaffolds, platform-specific acceptance and performance tests. Cross-platform app behavior, not pixel identity, is the goal. Core-produced headers, libraries, schemas and fixtures are versioned, digest-verified inputs, not independently maintained forks.

## Compatibility and release
Current *proposed* compatibility IDs: nulang-embed/1, nulang-ui/1, nulang-ui-msg/1 and mobile-runtime. These are not a claim that all are integrated in Core main. The bytecode/language version and actual SDK digests must come from the exact qualified upstream build. No JIT, runtime executable-code generation, native-codegen, Wasmtime or dynamic loader in mobile runtime dependency graph. Respect the exact upstream mobile runtime gate. No silently accepted unknown protocol version, arbitrary native action or stale patch revision.

The source lock is an audit of exact commits/trees/ordered parents, not a release lock or security attestation. Independent review and immutable signed/checksummed build evidence are mandatory before any publish. Main stays protected; no force pushes, direct changes to main or approval bypass.
