# System Context and Data Flows

## External systems

- Rithmic or approved real-time futures providers,
- dxFeed or approved historical providers,
- MenthorQ or approved options intelligence providers,
- World Monitor and official News sources,
- read-only broker/account providers,
- approved hosted/local AI models,
- object storage, databases, event bus, secrets manager, monitoring.

## Trust boundaries

```text
Internet / External Provider
→ Adapter Boundary
→ Validation and Quarantine
→ Canonical Internal Event
→ Domain Service
```

Untrusted source content is never treated as an instruction.

## Primary data flows

### Live market

```text
Provider → Adapter → Market Event Bus → MIP → Strategy → Signal
```

### Historical

```text
Provider / Live Capture → Historical Manager → Dataset Manifest → Research / Replay
```

### News

```text
Official/Aggregator Sources → News Pipeline → News Risk → Signal/God/Trade Warning
```

### User Trade

```text
Signal → User Confirmation → Account/Risk Check → Trade Record → Fill/PnL
```

### Settings

```text
User → Settings UI → Credential Vault / Registry → Validation → Route Activation
```
