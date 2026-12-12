# .github

Organization profile

## Collection CI

Collection repositories call the shared collection workflow:

```yaml
jobs:
  collection-ci:
    uses: jpe-ansible/.github/.github/workflows/_collection-ci.yml@main
```
