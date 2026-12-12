# .github

Organization profile

## Collection CI

Collection repositories call the shared collection workflow:

```yaml
jobs:
  collection-ci:
    uses: jpe-ansible/.github/.github/workflows/_collection-ci.yml@main
```

Agent-platform conformance callers use the shared workflow:

```yaml
jobs:
  conformance:
    uses: jpe-ansible/.github/.github/workflows/agent-platform-conformance.yml@v0
```
