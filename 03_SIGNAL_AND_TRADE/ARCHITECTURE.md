# SixEyes Signal Intelligence Architecture

**Document ID:** `SIXEYES-SIGNAL-ARCH-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
**Owner:** `Signal Intelligence`  
**Primary markets:** `NQ`, `GC`

---

## 1. Purpose

Signal Intelligence transforms a validated Strategy evaluation into an explainable, Account-specific, time-bounded Signal.

It governs:

- Signal candidate creation,
- evidence assembly,
- Signal QA,
- Account/Risk/News/God activation gates,
- lifecycle and tradability,
- expiry and invalidation,
- user actions,
- fired-Signal presentation,
- theoretical outcome tracking,
- Signal-to-Trade handoff.

It does not place orders.

---

## 2. Constitutional separation

```text
SIGNAL GENERATED
≠ SIGNAL ACTIVE
≠ SIGNAL TRADABLE
≠ SIGNAL TAKEN
≠ TRADE CONFIRMED
```

A fired Signal exists only when:

```text
lifecycle_status = ACTIVE
tradability_status = TRADABLE
```

---

## 3. Canonical pipeline

```text
Strategy evaluation
→ Signal candidate
→ Evidence assembly
→ Signal QA
→ News gate
→ Account Rule gate
→ Deterministic Risk gate
→ God Engine activation gate
→ Lifecycle activation
→ Fired Signal publication
→ User WATCH / IGNORE / TAKE TRADE
→ Expiry, invalidation, consumption, or archival
→ Theoretical outcome tracking
```

---

## 4. Core states

### Lifecycle

```text
FORMING
VALIDATING
ACTIVE
EXPIRED
INVALIDATED
BLOCKED
RESEARCH_ONLY
ARCHIVED
```

### Tradability

```text
TRADABLE
NOT_TRADABLE
CONSUMED
```

### User action

```text
NONE
WATCHING
IGNORED
TAKE_TRADE_STARTED
TAKEN
```

### Candidate result

```text
RESEARCH_CANDIDATE
PRODUCTION_CANDIDATE
BLOCKED_CANDIDATE
REJECTED_CANDIDATE
```

---

## 5. Hard invariants

- Only `ACTIVE` Signals may be `TRADABLE`.
- `EXPIRED`, `INVALIDATED`, `BLOCKED`, `RESEARCH_ONLY`, and `ARCHIVED` are never tradable.
- A consumed Signal cannot create a second confirmed Trade unless an explicit multi-entry contract exists.
- Signal expiry does not close an already-confirmed Trade.
- Signal invalidation after Trade confirmation does not mutate the Trade automatically.
- Account, Risk, News, Security, Licensing, and God hard blocks cannot be bypassed.
- A Signal must reference an actual futures contract.
- All price levels must be tick-aligned.
- `TAKE TRADE` always revalidates current state and actual position details.
- WATCH and IGNORE do not create Trades.
- Theoretical Signal outcome remains separate from actual Trade outcome.

---

## 6. Artifact hierarchy

```text
SignalCandidate
SignalQAResult
SignalActivationDecision
SignalLifecycleSnapshot
FiredSignal
SignalUserAction
TheoreticalSignalOutcome
```

Each artifact is versioned and auditable.

---

## 7. Evidence integrity

A Signal preserves references to:

- Strategy Specification and Genome,
- Campaign and Generation,
- Market State,
- Market Context,
- Institutional Assessment,
- options/dealer evidence,
- News Risk,
- Account Rule decision,
- Position Proposal,
- Risk decision,
- God decision,
- data quality,
- provider/plugin/model health,
- negative evidence,
- conflicts,
- formula and schema versions.

---

## 8. Human control

The terminal may offer:

```text
TAKE TRADE
WATCH
IGNORE
FULL ANALYSIS
```

Only the user can confirm a Trade.

The Signal system cannot submit an order or create an actual Trade without explicit confirmation.
