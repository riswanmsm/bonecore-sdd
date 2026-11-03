# Requirements Specification (EARS Grammar Standard)

## Ubiquitous Requirements (Always Active)
* U-01: THE SYSTEM SHALL persist all transactions and state transitions to SQLite with WAL mode enabled.
* U-02: THE SYSTEM SHALL execute all tool calls through pre-flight schema validation before dispatch.

## Event-Driven Requirements (WHEN ... THE SYSTEM SHALL ...)
* E-01: WHEN an agent proposes a file modification, THE SYSTEM SHALL execute AST linting and property invariants prior to disk write.
* E-02: WHEN network connectivity to an external provider is severed, THE SYSTEM SHALL fallback to local cached embeddings within 50ms.
* E-03: WHEN an operator triggers emergency halt, THE SYSTEM SHALL abort all active agent loops and roll back uncommitted database transactions.

## State-Driven Requirements (WHILE ... THE SYSTEM SHALL ...)
* S-01: WHILE the system is in degraded offline mode, THE SYSTEM SHALL reject non-idempotent mutation requests.

## Optional Feature Requirements (WHERE ... THE SYSTEM SHALL ...)
* O-01: WHERE an MCP server is registered, THE SYSTEM SHALL dynamically expose its tool schemas to the active agent crew.

## Complex / Unwanted Behavior Requirements (IF ... THEN THE SYSTEM SHALL ...)
* C-01: IF a concurrency conflict or double-write is detected, THEN THE SYSTEM SHALL abort the second transaction, record a conflict journal, and notify the operator.
