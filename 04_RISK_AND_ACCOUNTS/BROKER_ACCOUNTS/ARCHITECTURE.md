# Broker Account Architecture

**Document ID:** `SIXEYES-BROKER-ACCOUNT-001`  
**Version:** `1.0.0-frozen.1`  
**Status:** `FROZEN — RC1`
## 1. Purpose

Represent brokerage Account identity, connection health, read permissions, margin context, commission profile, and user-defined risk limits without exposing credentials or enabling automatic execution.

## 2. Broker Account record

```text
broker_account_id
account_id
broker_name
account_type
external_account_reference_masked
currency
status
connection_status
credential_reference
permissions
margin_profile_id
commission_profile_id
user_risk_policy_id
created_at
updated_at
```

## 3. Connection states

```text
NOT_CONFIGURED
AUTHENTICATING
CONNECTED
DEGRADED
STALE
AUTHENTICATION_FAILED
ENTITLEMENT_MISSING
DISCONNECTED
DISABLED
```

Connection does not imply execution permission.

## 4. Permission states

```text
READ_BALANCE
READ_POSITIONS
READ_ORDERS
READ_FILLS
READ_MARGIN
ORDER_ROUTING_AVAILABLE
ORDER_ROUTING_DISABLED
```

SixEyes v3 keeps routing disabled by Constitution even when a broker technically supports it.

## 5. Margin profile

Store:

- initial margin,
- maintenance margin,
- intraday margin,
- available margin,
- excess liquidity,
- provider timestamp,
- freshness,
- source,
- verification state.

Stale required margin data blocks margin-dependent sizing.

## 6. Commission profile

Store effective-dated:

- commission per side,
- exchange fees,
- clearing fees,
- platform fees,
- other fixed costs,
- source and verification state.

## 7. User limits

Broker Accounts use versioned User Risk Policies.

A user limit may be stricter than the broker's operational limit and therefore becomes the effective restriction.

## 8. Credentials

Only the Credential Vault stores secrets.

The Account stores a `credential_reference` and masked external identity.
