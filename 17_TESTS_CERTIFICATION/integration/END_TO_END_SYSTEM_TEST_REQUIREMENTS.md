# End-to-End System Test Requirements

Future executable tests must prove:

- live source event reaches normalized evidence, MIP, Strategy, Signal Candidate and Historical capture,
- expired MIP dependency prevents activation,
- Account/Risk hard block prevents God approval and Signal activation,
- active Signal can be explicitly selected and converted to a manual Trade record,
- Trade creation never sends an order,
- News window can expire an unconsumed Signal but does not close a Trade,
- runtime kill switch blocks subsequent activations,
- credential revocation invalidates routes,
- provider fallback is visible and caps confidence,
- Historical replay reconstructs exact decision evidence,
- research promotion requires validation and Governance,
- Genome Deck cannot mutate production state,
- every critical workflow has a complete audit trace.
