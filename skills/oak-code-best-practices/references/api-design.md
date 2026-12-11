# API organization and inbound flow

The application API is the inbound boundary. It converts external requests into calls to feature public capabilities and translates outcomes back to the external protocol. Keep business policy, persistence, external SDK calls and use-case orchestration outside it.

## Group by transport, then responsibility

For one transport, prefer a flat responsibility-based API. When multiple transports or substantial transport-specific concerns exist, group by transport first, then by role. Do not group the application API by business feature in this reference architecture.

```text
api/
  controllers/
  contracts/
    requests/
    responses/
  middleware/
  routes/
  handlers/
```

For multiple genuinely distinct transports or a larger transport boundary:

```text
api/
  <transport>/
    routing/
      routes/
      controllers/
    contracts/
      requests/
      responses/
      mappers/
    pipeline/
      middleware/
      guards/
      filters/
      handlers/
  <other-transport>/
  common/
```

These names are a vocabulary, not a required scaffold. Use the framework's idiomatic equivalents. Do not introduce grouping levels, duplicate routing registries or empty folders just to match the example. Common is optional and only for genuinely transport-neutral inbound code; it is not the application-wide shared layer.

| Group | Responsibility |
| --- | --- |
| routing | Entry points and endpoint registration; controllers delegate to feature public operations |
| contracts | External request/response shapes, syntactic validation, serialization and mapping |
| pipeline | Request lifecycle concerns such as authentication extraction, access checks, middleware, transport error translation and filters |
| common | Reusable inbound-boundary concerns across transports, only if actually needed |

Keep controllers, route registration and transport-specific handlers discoverable. Group by mechanism where useful, not by feature. Do not duplicate a feature's internal contracts in the API unless transport compatibility or representation differences justify a separate contract. Transport validation does not replace domain invariants or resource-level authorization.

## Reading and dependency flow

Inbound request -> routing and pipeline -> controller -> feature public operation -> response mapping or error translation. The exact middleware and routing order depends on the framework; this is a conceptual flow, not a prescribed execution sequence.

Controllers should read as small orchestrators of transport concerns: interpret validated input, delegate, translate output. They should not call infra directly. Feature public interfaces are protocol-neutral where feasible, and features do not import the application's API. The composition root assembles dependencies. Preserve protocol-specific status, error, authentication and authorization semantics.

For non-HTTP applications adapt controllers, contracts and pipeline to the actual inbound mechanism (commands, consumed events, jobs or UI). Do not force a transport abstraction when there is no meaningful boundary.

## Choose the smallest useful grouping

- Small or single-transport API: direct responsibility folders or files; no routing/pipeline wrapper if unnecessary.
- Growing API: group related roles under routing, contracts and pipeline when independent concerns become difficult to locate.
- Multiple transports: keep transport-specific responsibilities together; share only demonstrated common concerns.

Check that a developer can trace an external operation from entry point to its feature boundary and response without navigating scattered helpers. Validate adopted dependency boundaries and transport contracts; use tests for malformed input, authorization, mapping and failure semantics when relevant. Avoid mandatory migrations of existing framework conventions.
