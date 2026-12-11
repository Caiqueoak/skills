# API organization and inbound flow

The application API is the inbound boundary. It converts external requests into calls to feature public capabilities and translates outcomes back to the external protocol. Keep business policy, persistence, outbound SDK calls and use-case orchestration outside it.

## Conventional folder vocabulary

Prefer widely recognized responsibility names and the framework's idiomatic conventions rather than inventing a taxonomy. DTO means Data Transfer Object: a representation used to transfer data across a boundary, not a domain entity. Use dto/ (or the framework's established dtos/ or schemas/ convention) for transport data. A contract is a broader concept than a DTO and can include interfaces, error semantics and behavioral promises.

For a single transport, start with direct responsibility folders:

```text
api/
  controllers/
  dto/
    requests/
    responses/
  middleware/
  routes/
  mappers/
  filters/
  guards/
```

Create only the folders needed. Requests and responses may live directly in dto/ until separating them improves navigation. Routes may be declared in controllers when the framework supports it; do not duplicate registration.

| Folder | Responsibility |
| --- | --- |
| controllers | Inbound entry points that delegate to feature public operations |
| dto | Transport-specific request and response data shapes and their syntactic validation |
| routes | Endpoint registration where separate from controllers |
| middleware | Cross-cutting request/response processing |
| guards | Entry-point access checks when supported by the framework |
| filters | Transport exception translation or other framework-defined filtering |
| interceptors | Framework-defined interception of execution or responses |
| mappers | Nontrivial conversions between transport DTOs and internal representations |
| validators | Transport-specific validation when separate from DTOs |
| handlers | Inbound protocol or event handlers where applicable |

Do not introduce routing/, contracts/ or pipeline/ as mandatory wrapper folders. They describe conceptual groups, not universal naming conventions. Keep roles adjacent unless a real transport or framework boundary justifies another level.

## Group by transport when necessary

When multiple distinct transports exist, group transport-specific responsibilities together, not by business feature:

```text
api/
  http/
    controllers/
    dto/
      requests/
      responses/
    routes/
    middleware/
    filters/
  websocket/
    handlers/
    dto/
  common/
```

This is an abstract transport example, not a required technology choice. Common is optional and only for genuinely transport-neutral inbound concerns; it is not the application-wide shared layer. Prefer existing framework terminology if it communicates the role more clearly.

## Reading and dependency flow

Inbound request -> route and middleware/guards -> controller -> feature public operation -> response DTO or error translation. The exact lifecycle order depends on the framework.

Controllers should read as small orchestrators of transport concerns: interpret validated input, delegate, translate output. They should not call infra directly. Feature public interfaces are protocol-neutral where feasible, and features do not import the application's API. The composition root assembles dependencies. Preserve protocol-specific status, error, authentication and authorization semantics.

Do not duplicate feature data contracts unless transport compatibility or representation differences justify a separate DTO. Transport validation does not replace domain invariants or resource-level authorization.

For non-HTTP applications adapt the entry points, DTOs and lifecycle components to the actual inbound mechanism (commands, consumed events, jobs or UI). Do not force a transport abstraction when there is no meaningful boundary.

## Choose and verify

Start with direct folders or files; subdivide DTOs or group distinct transports only when it improves locality and discovery. Avoid mandatory migrations of existing framework conventions and empty scaffolding. Check that developers can trace an external operation from entry point to its feature boundary and response. Validate adopted dependency boundaries and transport contracts; test malformed input, authorization, mapping and failure semantics where relevant.
