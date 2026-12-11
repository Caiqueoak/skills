# Readability and orchestration

Prefer what before how at every level. Correctness and security remain constraints. A reader should understand the main operation before inspecting implementation details.

| Practice | Apply when | Avoid |
| --- | --- | --- |
| Semantic extraction | A named method explains a meaningful decision or operation, even once | Extracting obvious one-line forwarding calls |
| Orchestration | A method coordinates several meaningful steps | Hiding ordering, failures or side effects |
| Stepdown order | Public entry points precede their helpers in approximate call order | Mechanical sorting that breaks locality or language conventions |
| Consistent abstraction level | High-level operations mix with mechanism | Moving details into distant unrelated classes |
| Semantic naming | Names explain intent, ownership, predicates and outcomes | Generic managers, helpers, flags or misleading verbs |
| Guard clauses | Exceptional branches obscure the normal flow | Early returns that obscure cleanup or invariants |
| OOP | Objects own behavior, state, collaborators or invariants | Stateless utility classes and inheritance without substitutability |

## Abstract OOP examples

These use placeholders for behavior, not a prescribed product or technology.

Before (Python):
```python
class Operation:
    def execute(self, item):
        if not item.is_valid or item.is_locked:
            raise ValueError("Invalid state")
        result = self.processor.process(item.value)
        self.store.write(item.key, result)
        return result
```

After:
```python
class Operation:
    def execute(self, item):
        self.ensure_eligible(item)
        result = self.processor.process(item.value)
        self.store.write(item.key, result)
        return result

    def ensure_eligible(self, item):
        if not item.is_valid or item.is_locked:
            raise ValueError("Invalid state")
```

The named guard makes the decision explicit. Direct, already meaningful collaborator calls need no wrappers. If the rule belongs to the item, move it into that object when ownership and invariants justify it.

Before (TypeScript):
```typescript
class State {
  constructor(public active: boolean) {}
}
class Operation {
  execute(state: State): void {
    state.active = false;
  }
}
```
After:
```typescript
class State {
  constructor(private active: boolean) {}
  deactivate(): void {
    this.active = false;
  }
}
class Operation {
  execute(state: State): void {
    state.deactivate();
  }
}
```
Encapsulation protects ownership; if an orchestrator has no other responsibility, remove it rather than keeping a redundant class.

Review: Can the reader describe the normal flow without opening helpers? Are failure and effect boundaries visible? Does each extraction pay for its navigation cost? Are names truthful and levels consistent? Prefer OOP when useful, pure functions for simple stateless transformations.
