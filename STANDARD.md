# jpe-ansible Collection Standard

> **AI agents:** These rules are deliberate. Never loosen them or treat a
> deviation as precedent. This includes CI home, README badges, and Branching.
> Changing this standard requires the operator.

The [Ansible community collection requirements](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html)
are the full text of every requirement. This file does not repeat them; it
summarizes how jpe-ansible applies them.

## Branching

jpe-ansible is trunk-based: main only, no develop, release/*, or hotfix/*
branches. Every change reaches main through a pull request whose required
checks all pass. Pull requests use squash merge only. Commits are signed,
history is linear, and ruleset bypass is disabled. These are organization
rules, not deviations.

[Collection branch name and configuration requirement][req-branch]

## Two layers

- `ansible-collection-<app>` is fully generic: no address, host, agent, person,
  channel or path of ours, no environment lookup in a role, an argument spec and
  a README for every role, and every collection it uses declared in galaxy.yml.
- `ansible-<group>` holds only our inventory, values and playbooks, and no
  roles.

## Keeping informed

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#keeping-informed)

- Maintainers follow collection announcements and the contributor Forum group;
  maintainers manage their subscriptions and memberships.

## Communication and working groups

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#communication-requirements)

- Collection READMEs welcome participation, link Get Help, and name the Forum
  tag and group; collection files are checked in review.
- GitHub Discussions are disabled unless currently used.
- The public Forum tag and group are absent; see the deviation.

## Collection infrastructure

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure)

- Public repos accept outside reports through free GitHub Issues.
- Each collection provides a compatible Code of Conduct and links it from its
  README or root Code of Conduct file.
- Collection files and shared CI govern Galaxy artifacts, licenses, and package
  contents; see also the licensing section.

## Python compatibility

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#python-compatibility)

- Metadata, dependencies, and docs declare supported controller and target
  Python versions and any exceptions; shared CI tests supported versions.
- Changelogs and release policy treat dropped Python support as breaking.

## Module and plugin utilities

[utilities](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html)

- Utility files document internal-only status and use private names when needed;
  public-to-private changes require a major release.

## Repository structure

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#repository-structure-requirements)

- Collection files provide galaxy.yml tags, root README, and
  meta/runtime.yml with the minimum ansible-core version; optional execution
  environment dependencies live in metadata.
- Public content uses supported plugin directories and remains usable from an
  installed collection with only allowed directories.
- Collection files and shared CI check metadata and structure.

## Documentation requirements

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#documentation-requirements)

- Docs use Ansible links and macros; contributor guidance lives in README.md or
  CONTRIBUTING.md.
- Module and plugin docs cover examples, return data, FQCNs, Python support,
  and collection version metadata where applicable.
- Collection files and shared CI enforce documentation and sanity checks.

## Contributor workflow

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#changelogs)

- Changelogs use the required format and categories; READMEs or contributor
  docs explain release and deprecation policy.
- Collection metadata, changelogs, and release review apply semantic versioning;
  see breaking changes below.

## Breaking changes and deprecation

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#versioning-and-deprecation)

- Patch releases fix bugs; minor releases add features or deprecations without
  removing content or changing existing behavior.
- Removals, behavior breaks, and dropped Python support require a major release;
  changelogs and release approval enforce this.
- Collections stay 0.x; a major release requires operator approval, and agents
  never cut one. See deviation.

## Naming

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-naming)

- Use compact namespace.collection names; information and facts modules use
  `_info` or `_facts` naming and behavior.
- Collection files and docs implement naming; shared CI checks applicable
  sanity rules.

## Galaxy namespaces

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#requesting-galaxy-namespaces)

- New namespaces follow the Galaxy request process; collection metadata and
  request records show compliance.

## Licensing

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-licensing-requirements)

- Collection license files and source headers follow the GPL-compatible rules
  for modules, utilities, plugins, tests, and non-code content.
- Collection review and supported shared CI checks enforce license and artifact
  requirements.

## Contributor license agreements

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#contributor-license-agreements)

- Contribution files require no CLA beyond the DCO or a provenance-only
  agreement; the collection repo owns this policy.

## Repository management

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#repository-management)

- Git tags identify releases; Galaxy artifacts use tagged source and build
  changes are documented for reproducibility.
- Release tags exactly match the Galaxy version; the floating v&lt;major&gt; tag
  is for internal Git consumers, not a release tag.
- Older v0.1.x tags remain because history is never rewritten; see deviation.

## CI home

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#ci-testing)

- Every Ansible-specific CI definition for jpe-ansible lives only in this
  repository. Collection repositories use only
  `jpe-ansible/.github/.github/workflows/_collection-ci.yml@v0` as their
  Ansible CI caller.
- Generic enterprise-wide gates remain in `JacobPEvans/.github`:
  `_ci-gate`, `_disclosure-gate`, `_markdown-lint`, `_zizmor`, `_release`,
  `_org-index`, and `openhands-review`. Collection CI also reuses the generic
  `_token-limits.yml` and `renovate-config-validate.yml` workflows there.
- `precommit/ansible.yaml` is the one definition of the Ansible lint. The
  shared lint job runs it over the whole repository, and the Git hooks on a
  workstation run it over the pushed files. A repository needs only its
  `.ansible-lint` file, no `ansible-lint` hook of its own.
- Collection CI tests supported ansible-core versions, Python, sanity rules,
  caller pre-commit hooks, repository tests, changelog fragments,
  and built collection artifacts; rulesets require checks before merge.
- Molecule is opt-in through `molecule_enabled: true`. An empty
  `molecule_scenarios` list selects scenarios with changed files under
  `molecule/<scenario>/`; an explicit JSON list selects named scenarios.
  Set `molecule_discover_all_scenarios: true` to run all discovered scenarios.
- The caller's `.pre-commit-config.yaml` runs when present, with only the
  `ansible-lint` hook skipped because the shared ansible-lint job runs it.
  Repository tests use `repository_test_command` when provided, otherwise
  pytest runs when `tests/` contains pytest files.

## README badges

Collection READMEs use these badges, replacing `<repo>` with the collection
repository name and `<ci>` with its workflow file name:

```markdown
[![CI][ci-badge]][ci-workflow]
[![Release][release-badge]][release-url]
[![License][license-badge]][license-url]

[ci-badge]: https://github.com/jpe-ansible/<repo>/actions/workflows/<ci>/badge.svg?branch=main
[ci-workflow]: https://github.com/jpe-ansible/<repo>/actions/workflows/<ci>?query=branch%3Amain
[release-badge]: https://img.shields.io/github/v/release/jpe-ansible/<repo>?sort=semver
[release-url]: https://github.com/jpe-ansible/<repo>/releases
[license-badge]: https://img.shields.io/github/license/jpe-ansible/<repo>
[license-url]: LICENSE
```

## When moving modules between collections

[Source][move]

[move]: https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#when-moving-modules-between-collections

- Collection source, changelogs, dependency metadata, and migration docs
  preserve compatibility, licensing, and contributor requirements during moves.

## Development conventions

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#development-conventions)

- Module code and tests implement Ansible conventions, idempotency, check_mode,
  and dedicated `_info` or `_facts` query modules.
- Shared CI checks applicable sanity and module tests.

## Collection dependencies

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-dependencies)

- galaxy.yml declares published dependencies with stable lower bounds and valid
  ranges; inclusion review checks applicable restrictions.
- Shared CI resolves dependencies and may test their main branches for early
  compatibility feedback.

## Other requirements

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#other-requirements)

- Collection inclusion changes follow the Ansible package process; collection
  files and inclusion review provide evidence.

## Deviations

### DEVIATION — Galaxy release version

Collections stay on 0.x. A major release requires operator approval; agents
never cut a major release. Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure).

### DEVIATION — Release tags

Release tags exactly match the Galaxy version, such as 0.1.1. A floating
v&lt;major&gt; tag stays for internal consumers that pin by Git; it is not a
release tag. Older v0.1.x-style tags remain because history is never rewritten.
Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#repository-management).

### DEVIATION — Issue reporting

Issues stay enabled on public repos so outside users can report problems.
Agents never file their work in public issues. Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure).

### DEVIATION — Forum tag and group

The public Forum tag and group are absent.
Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#communication-requirements).

## DRY collection CI

Each collection keeps CI as a thin caller of this repo's shared
.github/workflows/_collection-ci.yml@v0 workflow. Never copy workflow logic
into a collection repo. Shared values are parameters, not repeated literals.

[req-branch]: https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#branch-name-and-configuration
