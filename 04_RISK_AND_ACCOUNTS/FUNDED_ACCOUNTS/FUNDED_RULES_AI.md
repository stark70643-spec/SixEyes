# Funded Account Rules AI Architecture

**Document ID:** `SIXEYES-FUNDED-RULES-AI-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

A low-cost or free-tier AI role may research and structure public Funded Account rules.

Its output is advisory and cannot activate a profile.

## 2. Approved inputs

- provider name,
- program and variant,
- stage,
- official terms,
- official rule pages,
- official FAQs and support articles,
- official announcements,
- user-provided current documents,
- dated source snapshots.

## 3. Source priority

```text
official legal or terms document
official rules page
official FAQ or support article
official announcement
user-provided signed/current document
reputable third-party summary
forum or social discussion
```

A third-party or social source cannot independently verify a critical rule.

## 4. Structured output

Every extracted field contains:

```text
rule_key
proposed_typed_value
unit
critical
source_record_ids
source_excerpt_reference
source_date
confidence
verification_state
notes
```

## 5. Conflict output

```text
rule_key
candidate_values
source_ranking
source_dates
critical
recommended_review_action
```

The AI does not resolve a critical conflict without evidence.

## 6. Safety boundaries

The AI may retrieve, summarize, extract, compare, and flag changes.

It may not:

- activate or supersede a Rule Profile,
- silently edit an active Account,
- approve a Signal or Trade,
- access credentials,
- invent missing rules,
- treat promotional wording as binding rules,
- expose private Account data unnecessarily.

## 7. Change detection

A periodic or user-triggered check may produce:

```text
NO_MEANINGFUL_CHANGE
NONCRITICAL_CHANGE
CRITICAL_CHANGE_CANDIDATE
SOURCE_REMOVED
SOURCE_CONFLICT
```

Only meaningful changes require user attention.

## 8. Model routing

Capability:

```text
FUNDED_RULES_RESEARCH
```

The AI Model Router selects an approved model and records provider, model, prompt version, structured-output schema, cost class, and result confidence.

## 9. Prompt privacy

Prompts contain no Credential Vault plaintext, full external account number, private token, or unapproved Trade history.
