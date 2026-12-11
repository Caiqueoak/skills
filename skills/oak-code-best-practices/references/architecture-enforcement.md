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

## Validation procedure

1. Inventory actual import graph, existing tools, CI and agreed boundaries. Choose checks that protect real risks.
2. Add rules to existing test/lint scripts or a dedicated architecture command; run locally and in CI.
3. Verify a permitted dependency passes and an intentionally prohibited dependency fails for the intended rule, using isolated fixtures or temporary changes that are reverted. Include a cycle, cross-feature private access, and API-to-infra or feature-to-API dependency cases if those rules are adopted. Test transport contracts separately; do not infer correct business ownership from directory names.
4. For legacy violations use a narrowly scoped documented baseline and prevent new violations; remove exceptions as fixed. Avoid blanket exclusions.
5. Report exact commands and outcomes, limitations (dynamic imports, runtime effects), and unexecuted checks. Do not claim validation from configuration alone.

Readability, semantic naming, abstraction quality and architecture suitability require judgment; automated metrics may inform review but must not dictate arbitrary class or method sizes.
