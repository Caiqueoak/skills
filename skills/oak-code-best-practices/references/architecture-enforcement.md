# Executable architecture checks

Protect the architecture the project actually chose, not the skill's preferred directory layout. Record adopted rules and exceptions alongside the project's architecture decisions. Prefer existing tooling and mature language-aware analyzers; avoid building custom parsers unless necessary.

| Ecosystem | Candidate tool |
| --- | --- |
| Python | Import Linter |
| TypeScript / JavaScript | dependency-cruiser |
| Java | ArchUnit |
| C# | ArchUnitNET or NetArchTest |

Check installed version and official syntax before using templates. Resolve aliases, re-exports, generated code and language-specific imports. Distinguish static dependency checks from runtime contracts and behavior tests.

## Starter checks

For a project adopting the reference architecture, consider domain independence, shared independence, cross-feature access through public entry points, no API-to-infra access outside justified composition boundaries, no feature-to-application-API dependency, no cycles, and external SDK confinement. Adjust for composition roots, outbound ports and explicitly selected direct dependencies.

For the selected API placement, add a simple filesystem or module-boundary check: centralized placement forbids feature-local api directories; feature-local placement forbids a root api directory. Apply only when the project adopts this reference choice. For feature-local placement allow controllers to access their own application/public modules, but forbid cross-feature controller imports and reverse dependencies from application, domain or public modules into any inbound API. Allow explicit composition-root registration. Verify both allowed and prohibited cases, including the alternate placement.

Example dependency-cruiser rule fragment (adapt paths to actual project):
```javascript
{
  name: "shared-independent",
  severity: "error",
  from: { path: "^src/shared/" },
  to: { path: "^src/(api|features|infra)/" }
}
```
Example ArchUnit test fragment (adapt package patterns to actual project):
```java
@ArchTest
static final ArchRule domainIndependent =
    noClasses().that().resideInAPackage("..domain..")
        .should().dependOnClassesThat()
        .resideInAnyPackage("..api..", "..infra..");
```
These are starter fragments, not complete configurations or tested project rules.

For frontend boundaries, consider page-to-page imports, presentational components importing state or API services, and duplication of authoritative business constants. Use language-aware lint or dependency checks; use contract fixtures and behavior tests for semantic consistency rather than relying on text searches alone.

## Validation procedure

1. Inventory actual import graph, existing tools, CI and agreed boundaries. Choose checks that protect real risks.
2. Add rules to existing test/lint scripts or a dedicated architecture command; run locally and in CI.
3. Verify a permitted dependency passes and an intentionally prohibited dependency fails for the intended rule, using isolated fixtures or temporary changes that are reverted. Include a cycle, cross-feature private access, and API-to-infra or feature-to-API dependency cases if those rules are adopted. Test transport contracts separately; do not infer correct business ownership from directory names.
4. For legacy violations use a narrowly scoped documented baseline and prevent new violations; remove exceptions as fixed; aim to reduce the baseline to zero where feasible. Avoid blanket exclusions.
5. Report exact commands and outcomes, limitations (dynamic imports, runtime effects), and unexecuted checks. Do not claim validation from configuration alone.

Readability, semantic naming, abstraction quality and architecture suitability require judgment; automated metrics may inform review but must not dictate arbitrary class or method sizes.
