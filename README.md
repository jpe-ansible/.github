# .github

Organization profile

## Collection CI

Collection repositories call the shared collection workflow:

```yaml
jobs:
  collection-ci:
    uses: jpe-ansible/.github/.github/workflows/_collection-ci.yml@v0
```

## Group repository CI

A repository with playbooks, a thin inventory and values calls one workflow.
It lints, reads the sample inventory with `tests/verify_inventory.yml`, runs every playbook in `tests/template_render/verify/`, and reports `gate / Merge Gate`:

```yaml
jobs:
  gate:
    permissions:
      contents: read
      pull-requests: read
    uses: jpe-ansible/.github/.github/workflows/_ansible-group.yml@v0
```

## Agent-platform conformance

Agent-platform conformance callers use the shared workflow:

```yaml
jobs:
  conformance:
    uses: jpe-ansible/.github/.github/workflows/agent-platform-conformance.yml@v0
```
