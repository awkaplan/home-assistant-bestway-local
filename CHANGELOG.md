# Changelog

## Unreleased

- Derive heating/idle from E32 (target reached) instead of heater codes 3 and 4.
- Wait up to 15 seconds for a control to show, and accept the pump's own low
  bubbles intensity. A control the spa does not apply is reported without marking
  it unavailable.

## 0.1.0 — unreleased

- Native local HA configuration and identity-preserving reconfiguration.
- AirJet V01 thermostat, switches, intensity selector and state sensors.
- Bounded protocol transactions, heartbeat, backoff, clean lifecycle and redacted diagnostics.
- Explicit iPhone/a-Shell Wi-Fi recovery helper.
- Protocol simulators and native HA lifecycle regression coverage.

Live status/provisioning confirmed during investigation. Integration install,
physical control writes and long-term restart behavior await owner validation.
