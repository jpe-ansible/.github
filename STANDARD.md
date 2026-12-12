# jpe-ansible Collection Standard

> **AI agents:** These rules are deliberate. Never loosen them or treat a
> deviation as precedent. Changing this standard requires the operator.

The [Ansible community collection requirements](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html)
are the full text of every requirement. This file does not repeat them; it
summarizes how jpe-ansible applies them.

## Organization branch and merge policy

jpe-ansible uses trunk on main only: no develop, release/*, or hotfix/*
branches. Pull requests use squash merge only. Commits are signed, history is
linear, required checks are strict, and ruleset bypass is disabled. These are
organization rules, not deviations. The organization's settings-as-code
repository declares and enforces them through organization rulesets and
repository settings.

## Keeping informed

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#keeping-informed)

- Maintainers follow collection announcements and the contributor Forum group;
  maintainers manage their subscriptions and memberships.

## Communication and working groups

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#communication-requirements)

- Collection READMEs welcome participation, link Get Help, and name the Forum
  tag and group; collection files are checked in review.
- GitHub Discussions are disabled unless currently used; tofu-github manages
  repository settings.
- Forum tag and group setup is pending operator action; see the deviation.

## Collection infrastructure

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure)

- Public repos accept outside reports through free GitHub Issues; tofu-github
  manages settings. Agent work goes to the private task tracker; see deviation.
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
- Collections stay 0.x until the operator decides on a major release; agents
  never cut a major release. See deviation.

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

## Branch name and configuration

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#branch-name-and-configuration)

- The organization policy above applies stronger protection on main;
  tofu-github declares the rules.
- Rulesets require linear history, strict checks, squash merge, signed commits,
  and no bypass.

## CI testing

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#ci-testing)

- Collection CI is a thin caller of this repo's shared
  .github/workflows/_collection-ci.yml workflow, added in a separate PR; it
  tests supported ansible-core versions, Python, and sanity rules.
- The shared workflow covers PR, release, devel or milestone, and scheduled
  runs; rulesets require checks before merge.
- Collection test files and shared CI enforce validation and justified ignores.

## When moving modules between collections

[Source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#when-moving-modules-between-collections)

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

Collections stay on 0.x until the operator decides on a major release. Agents
never cut a major release. Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure).

### DEVIATION — Release tags

Release tags exactly match the Galaxy version, such as 0.1.1. A floating
v&lt;major&gt; tag stays for internal consumers that pin by Git; it is not a
release tag. Older v0.1.x-style tags remain because history is never rewritten.
Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#repository-management).

### DEVIATION — Issue tracker use

Issues stay enabled on public repos so outside users can report problems.
Agents never file their work there; agent tasks and follow-ups go to the private
task tracker. Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#collection-infrastructure).

### DEVIATION — Forum tag and group

The public Forum tag and group are pending until the operator creates them.
Requirement:
[req](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html#communication-requirements).

## DRY collection CI

Each collection keeps CI as a thin caller of this repo's shared
.github/workflows/_collection-ci.yml workflow. Never copy workflow logic into a
collection repo. Shared values are parameters, not repeated literals.
