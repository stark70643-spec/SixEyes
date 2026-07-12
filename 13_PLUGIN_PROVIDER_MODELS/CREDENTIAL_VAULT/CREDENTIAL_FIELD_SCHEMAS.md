# Credential Field Schemas

A credential schema defines fields without storing values.

Example:

```text
credential_schema_id
provider
fields:
  - field_name
  - field_type
  - required
  - secret
  - validation_pattern
  - display_label
  - help_text
  - rotation_supported
  - expiry_supported
```

Rules:

- secret fields never enter logs,
- password managers and browser autofill may be permitted by policy,
- certificate/private-key upload uses dedicated secure handling,
- endpoint fields are configuration unless they contain secrets,
- account references are masked,
- validation errors never echo the submitted secret.
