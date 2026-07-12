# Credential Vault Security Test Requirements

Required future executable tests:

- encrypted payload differs from plaintext,
- tampering causes integrity failure,
- masked API response contains no secret,
- plaintext GET endpoint does not exist,
- logs contain no submitted secret,
- event payload contains no submitted secret,
- AI request contains no submitted secret,
- failed rotation preserves old active version,
- revoked credential cannot be used,
- unauthorized service cannot decrypt,
- backup restoration preserves encrypted versions,
- browser tests confirm no localStorage/sessionStorage secret persistence.
