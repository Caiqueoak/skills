# Reference architecture and responsibility catalog

This is an optional, recognizable starting point for modular applications, not a required folder template. Read architecture-oop.md for decision criteria. Inspect existing conventions and choose the simplest viable structure. For new applications identify inbound interfaces, business capabilities, outbound dependencies, shared foundations and ownership before creating folders. For existing applications preserve useful conventions and migrate incrementally only for concrete benefits.

## Alternative A: centralized API

```text
src/
  api/
    controllers/
    dto/
      requests/
      responses/
    middleware/
  features/
    <feature>/
      public/
      application/
        services/
        ports/
      domain/
        entities/
        value_objects/
        policies/
  infra/
    persistence/
      connections/
      repositories/
      models/
    clients/
    storage/
    messaging/
    cache/
  shared/
    config/
    security/
    observability/
    exceptions/
  <entrypoint>
```

In the centralized alternative, do not group the external api by feature. Group by conventional responsibility names (controllers, dto, routes, middleware, filters, guards and mappers as needed); group distinct transports before these roles when justified. Prefer established framework vocabulary across all layers rather than inventing grouping names. DTOs represent boundary data; contracts also include behavioral promises and interfaces. See api-design.md for the inbound structure and feature-design.md for capability identification and granularity. Do not create empty folders. Collapse application/domain subdivisions when flat feature modules are easier to understand; introduce them when orchestration and business rules have distinct complexity. Adapt names and exposure mechanisms to framework conventions, frontend, CLI, jobs or event-driven systems.

## Alternative B: feature-local API

```text
src/
  features/
    <feature>/
      api/
        controllers/
        dto/
        routes/
      public/
      application/
        services/
        ports/
      domain/
        entities/
        value_objects/
        policies/
  infra/
    persistence/
    clients/
    storage/
    messaging/
    cache/
  shared/
    http/
    config/
    security/
    observability/
  <entrypoint>
```

Select one placement for the application; never recommend a hybrid of root and feature-local API directories. In alternative B the entrypoint registers controllers and composes the application; shared/http contains only genuinely reusable inbound mechanisms and never feature-specific endpoints. Use conventional names and omit unnecessary folders. Both alternatives preserve public/ for cross-feature calls, separate from external API exposure. See api-design.md for selection criteria.

| Boundary | Responsibility | Exclude |
| --- | --- | --- |
| api (root or feature-local) | Inbound communication: controllers, transport DTOs, middleware, transport handlers | Business rules, database access |
| features/<feature>/public | Explicit public entry points and consumer-facing contracts | Transport controllers, private implementation details |
| application/services | Orchestrate feature operations and transactions | Transport parsing, low-level SDK calls |
| application/ports | Feature-owned outbound contracts when isolation pays off | Interfaces for every class by default |
| domain | Entities own identity/state/invariants; values represent concepts; policies own decisions; events describe domain occurrences | Infrastructure, transport dependencies |
| infra/persistence | Database connections, concrete repositories, storage models and mappings | Business policy |
| infra/clients | External API/SDK clients, grouped by provider or capability | Feature orchestration |
| infra/storage, messaging, cache | Concrete outbound resource adapters grouped by kind | Domain decisions |
| shared | Domain-neutral reusable foundations such as config, logging, security primitives and common errors | Feature-owned behavior or dependency on features |
| entrypoint/composition | Dependency assembly and lifecycle | Business rules |

A feature is a cohesive business or application capability, not an endpoint, table or technical mechanism. Define its purpose, ownership, operations and public boundary before subdividing it. Feature public entry points may re-export selected existing services; no facade class required. Other features consume public contracts, not private repositories or internal classes. Keep business ownership with features even when concrete persistence lives in infra; organize infra internally by capability and owner where needed. Do not move feature logic into shared just because it has multiple callers.

## Flow and dependencies

Runtime: inbound API -> feature public boundary -> application orchestration -> domain and outbound collaborators -> external systems. Shared supports independent layers. Runtime flow is not the import graph.

Recommended import rules when adopted:
- Centralized API accesses feature public boundaries and shared. Feature-local API may access its own application or public boundary and shared; it accesses other features only through their public boundaries. Composition root wires implementations and registers inbound entry points.
- Application, domain and public modules do not import inbound API code, regardless of placement.
- Feature application accesses its domain, shared and other feature public interfaces. It may depend directly on infra for simple designs, or on feature-owned ports for dependency inversion.
- Domain does not import API, infra or application orchestration.
- Infra may implement feature-owned ports and use relevant domain types; avoid importing orchestration. If a feature directly imports an adapter, ensure reverse imports do not create a cycle.
- Shared does not import features, API or infra. No module cycles. Cross-feature internal access is forbidden except explicit, justified composition or adapter contract access.
- Public exports are intentional; do not expose entire internals via wildcard exports.

## Choose and evolve

Small: flat feature modules, simple controllers and concrete adapters; no mandatory public folder if the module itself has a clear entry point. Growing: responsibility folders and explicit public exports. Complex: application/domain subdivisions, narrower ports and adapter contracts where warranted. Complexity, not file count, determines the choice.

For significant changes record drivers, alternatives (including simpler), chosen boundaries, dependency direction, ownership, risk and validation in the project's existing decision record. For minor changes a short rationale suffices. Preserve behavior and use incremental vertical slices. See architecture-enforcement.md for executable checks; enforce only adopted rules.
