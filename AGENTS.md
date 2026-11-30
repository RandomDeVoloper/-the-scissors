# Project implementation rules

- User requirement: do not add Event Tick or Cast nodes to gameplay systems. Use explicit references, Blueprint Interfaces, Event Dispatchers and scoped timers as appropriate.
- Factor repeated gameplay operations into parameterized functions or reusable components. Keep shared configuration in one authoritative variable; avoid duplicated literal nodes and copied logic chains.
- Inspect existing functions/components before adding another implementation. Keep result generation separate from visual animation.
- Back up Blueprint assets before structural edits. Check compilation and persisted connections/defaults; compilation alone does not prove runtime behavior.
- Report runtime verification honestly. Never claim a spin or other gameplay feature works without observing or testing it at runtime.
