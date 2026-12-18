"""Validate the standalone, domain-neutral code best practices skill."""

import unittest
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "oak-code-best-practices"
SKILL = SKILL_DIR / "SKILL.md"
REFERENCE = SKILL_DIR / "references" / "principles.md"
ARCHITECTURE = SKILL_DIR / "references" / "architecture-oop.md"
SECURITY = SKILL_DIR / "references" / "security.md"
TESTING = SKILL_DIR / "references" / "testing-validation.md"
REVIEW = SKILL_DIR / "references" / "review-audit.md"


class CodeBestPracticesTests(unittest.TestCase):
    def test_installable_and_self_contained(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("name: oak-code-best-practices", skill)
        self.assertIn("references/principles.md", skill)
        self.assertTrue(REFERENCE.is_file())
        self.assertIn("<!-- skill-source: Caiqueoak/skills -->", skill)
        self.assertIn("## Optional private override (on invocation)", skill)
        self.assertIn("~/.claude/skill-overrides/oak-code-best-practices.md", skill)
        self.assertIn("native file-reading tool or API", skill)
        self.assertNotIn("allowed-tools: Bash(", skill)

    def test_principles_are_explicit_and_not_absolutist(self):
        skill = SKILL.read_text(encoding="utf-8")
        reference = REFERENCE.read_text(encoding="utf-8")
        for expected in (
            "SOLID", "KISS", "YAGNI", "DRY", "SSOT", "SRP",
            "High cohesion", "low coupling", "locality",
            "Composition over inheritance", "Tell Don't Ask",
            "Law of Demeter", "Complexity ROI", "pure functions",
            "immutability", "explicit contracts", "red", "green", "refactor",
        ):
            with self.subTest(principle=expected):
                self.assertIn(expected.lower(), (skill + reference).lower())
        self.assertIn("not unconditional laws", skill)
        self.assertIn("What simpler alternative exists?", reference)
        self.assertIn("Intent First", reference)

    def test_intent_first_is_an_explicit_implementation_and_review_requirement(self):
        refs = SKILL_DIR / "references"
        skill = SKILL.read_text(encoding="utf-8")
        readability = (refs / "readability.md").read_text(encoding="utf-8")
        refactoring = (refs / "refactoring.md").read_text(encoding="utf-8")
        review = REVIEW.read_text(encoding="utf-8")
        for source in (skill, readability, refactoring, review):
            self.assertIn("Intent First", source)
        for expected in (
            "consistent level of abstraction", "even when used only once",
            "Incorrect", "Correct", "Unnecessary extraction",
            "private methods", "without opening", "side effects",
        ):
            self.assertIn(expected.lower(), readability.lower())
        self.assertIn("before finishing", skill.lower())
        self.assertIn("orchestration", review.lower())

    def test_python_orchestration_examples_preserve_behavior(self):
        readability = (SKILL_DIR / "references" / "readability.md").read_text(encoding="utf-8")
        for heading in (
            "### Incorrect: mixed abstraction levels (Python)",
            "### Correct: Intent First (Python)",
        ):
            with self.subTest(example=heading):
                section = readability.split(heading, 1)[1]
                example = section.split("```python\n", 1)[1].split("```", 1)[0]
                namespace = {}
                exec(example, namespace)
                operation = namespace["Operation"]()
                calls = []

                def process(values):
                    calls.append(("process", values))
                    return len(values)

                def write(key, result):
                    calls.append(("write", key, result))

                operation.processor = SimpleNamespace(process=process)
                operation.store = SimpleNamespace(write=write)
                item = SimpleNamespace(key="key", is_valid=True, is_locked=False)
                self.assertEqual(operation.execute(item, [" A ", "", " B "]), 2)
                self.assertEqual(calls, [("process", ["a", "b"]), ("write", "key", 2)])

                for is_valid, is_locked in ((False, False), (True, True)):
                    calls.clear()
                    item.is_valid = is_valid
                    item.is_locked = is_locked
                    with self.assertRaisesRegex(ValueError, "Invalid state"):
                        operation.execute(item, ["A"])
                    self.assertEqual(calls, [])

    def test_feature_local_api_is_the_preferred_default(self):
        refs = SKILL_DIR / "references"
        architecture = (refs / "architecture-guide.md").read_text(encoding="utf-8")
        api = (refs / "api-design.md").read_text(encoding="utf-8")
        skill = SKILL.read_text(encoding="utf-8")
        for source in (architecture, api, skill):
            self.assertIn("feature-local API", source)
            self.assertIn("preferred default", source)
        self.assertIn("src/features/", skill)
        self.assertIn("src/shared/", skill)
        self.assertIn("justify", api)
        self.assertIn("never recommend a hybrid", architecture)
        self.assertLess(
            architecture.index("## Preferred default: feature-local API"),
            architecture.index("## Alternative: centralized API"),
        )

    def test_scope_and_review_criteria(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("Do not initiate unrelated rewrites", skill)
        self.assertIn("report what passed, failed, or could not run", skill)
        self.assertIn("Distinguish correctness or safety defects from preferences", skill)
        self.assertIn("For **review**", skill)
        self.assertIn("For **refactoring**", skill)

    def test_expanded_modes_and_installable_references(self):
        skill = SKILL.read_text(encoding="utf-8")
        for mode in (
            "Architecture design or review", "Repository audit",
            "Commit / pull-request review", "Test suite audit and improvement",
            "Focused code review",
        ):
            self.assertIn(mode.lower(), skill.lower())
        for file in (ARCHITECTURE, SECURITY, TESTING, REVIEW):
            self.assertTrue(file.is_file())
            self.assertIn("references/" + file.name, skill)

    def test_oop_security_and_test_quality_are_covered(self):
        a = ARCHITECTURE.read_text(encoding="utf-8").lower()
        s = SECURITY.read_text(encoding="utf-8").lower()
        t = TESTING.read_text(encoding="utf-8").lower()
        r = REVIEW.read_text(encoding="utf-8").lower()
        for topic in ("encapsulation", "abstraction", "polymorphism", "inheritance", "composition", "substitutability", "invariants", "architecture", "dependency direction"):
            self.assertIn(topic, a)
        for topic in ("authentication", "authorization", "least privilege", "untrusted input", "secrets", "dependencies", "supply-chain", "ci", "threat"):
            self.assertIn(topic, s)
        for topic in ("red → green → refactor", "unit", "integration", "contract", "end-to-end", "assertion", "flaky", "mutation", "coverage", "regression", "negative"):
            self.assertIn(topic, t)
        for topic in ("repository audit", "commit review", "pull-request review", "architecture review", "path and line", "confidence", "not run"):
            self.assertIn(topic, r)

    def test_no_cross_skill_references_or_concrete_examples(self):
        joined = "\\n".join(
            file.read_text(encoding="utf-8")
            for file in (SKILL, REFERENCE, ARCHITECTURE, SECURITY, TESTING, REVIEW)
        ).lower()
        for disallowed in (
            "skills/flow", "skills/discovery", "flow skill", "discovery skill",
            "diet app", "nutrition", "food log", "_flow/", "e.g.",
        ):
            with self.subTest(text=disallowed):
                self.assertNotIn(disallowed, joined)


    def test_reference_layout_and_frontend_ownership(self):
        refs = SKILL_DIR / "references"
        skill = SKILL.read_text(encoding="utf-8")
        architecture = (refs / "architecture-guide.md").read_text(encoding="utf-8")
        api = (refs / "api-design.md").read_text(encoding="utf-8")
        feature = (refs / "feature-design.md").read_text(encoding="utf-8")
        frontend = (refs / "frontend-guide.md").read_text(encoding="utf-8")
        self.assertIn("references/frontend-guide.md", skill)
        self.assertIn("centralized API", architecture)
        self.assertIn("feature-local API", architecture)
        self.assertIn("never recommend a hybrid", architecture)
        self.assertIn("index.ts", feature)
        self.assertIn("prompts/", architecture)
        self.assertIn("public boundary", api)
        self.assertIn("presentation", frontend)
        self.assertIn("authoritative", frontend)
        self.assertIn("contract", frontend)
        self.assertIn("Angular", frontend)
        for source in (architecture, api, feature, frontend):
            self.assertNotIn("_flow/", source)
            self.assertNotIn("comite", source.lower())


    def test_backend_layout_uses_owned_and_shared_infrastructure(self):
        architecture = (
            SKILL_DIR / "references" / "architecture-guide.md"
        ).read_text(encoding="utf-8")
        layouts = [
            section.split("```text\n", 1)[1].split("```", 1)[0]
            for section in (
                architecture.split("## Alternative: centralized API", 1)[1],
                architecture.split("## Preferred default: feature-local API", 1)[1],
            )
        ]
        for layout in layouts:
            self.assertIn("\n      infra/\n", layout)
            self.assertIn("\n  shared/\n", layout)
            self.assertIn("\n    infra/\n", layout)
            self.assertIn("\n  dev/\n", layout)
            self.assertNotIn("\n  infra/\n", layout)
        self.assertIn("\n  api/\n", layouts[0])
        self.assertNotIn("\n      api/\n", layouts[0])
        self.assertNotIn("\n  api/\n", layouts[1])
        self.assertIn("\n      api/\n", layouts[1])
        self.assertIn("recommended default", architecture)
        self.assertIn("justify a simpler or more suitable alternative", architecture)

    def test_application_orchestration_roles_are_alternatives_not_mandatory_layers(self):
        refs = SKILL_DIR / "references"
        skill = SKILL.read_text(encoding="utf-8")
        architecture = (refs / "architecture-guide.md").read_text(encoding="utf-8")
        api = (refs / "api-design.md").read_text(encoding="utf-8")
        self.assertIn("Prefer cohesive application services", skill)
        self.assertIn("Services, use cases and handlers", architecture)
        for expected in (
            "Application service", "Domain service", "Use case",
            "Transport handler", "Application handler",
            "one operation", "distinct dependencies", "CQRS",
            "one orchestration owner", "forwarding chain",
            "Intent First",
        ):
            self.assertIn(expected.lower(), architecture.lower())
        self.assertIn("application handler", api.lower())
        self.assertIn("transport concerns", api.lower())
        preferred_layout = architecture.split(
            "## Preferred default: feature-local API", 1
        )[1].split("```", 2)[1]
        self.assertIn("services/", preferred_layout)
        self.assertNotIn("use_cases/", preferred_layout)
        self.assertNotIn("handlers/", preferred_layout)

    def test_backend_ownership_and_verification_are_consistent(self):
        refs = SKILL_DIR / "references"
        architecture = (refs / "architecture-guide.md").read_text(encoding="utf-8")
        feature = (refs / "feature-design.md").read_text(encoding="utf-8")
        checks = (refs / "architecture-enforcement.md").read_text(encoding="utf-8")
        self.assertIn("owner of the primary port", architecture)
        self.assertIn("owning feature's composition module", architecture)
        self.assertIn("The rest of shared must not import shared/infra", architecture)
        self.assertIn("src/dev/", architecture)
        self.assertIn("repository-root tests/", architecture)
        self.assertIn("architecture-guide.md for adapter ownership", feature)
        self.assertIn("absence of a root infra/ directory", checks)
        self.assertIn("conditional registration", checks)
        self.assertIn("local and production composition modes", checks)
        self.assertIn("intentionally prohibited dependency or path fails", checks)


if __name__ == "__main__":
    unittest.main()
