# jpe-ansible 📘

**Playbooks, not play-by-ear.** Ansible collections for applications and the
tooling around them.

<p align="center">
  <a href="https://docs.jacobpevans.com"><img src="https://img.shields.io/badge/docs-docs.jacobpevans.com-4FB3A9?style=flat-square" alt="Documentation" /></a>
  <a href="https://www.apache.org/licenses/LICENSE-2.0"><img src="https://img.shields.io/badge/license-Apache--2.0-2F7E78?style=flat-square" alt="Apache-2.0" /></a>
  <a href="https://www.conventionalcommits.org"><img src="https://img.shields.io/badge/commits-Conventional-E06B4A?style=flat-square" alt="Conventional Commits" /></a>
</p>

## What lives here

- Application and AI collections:
[`apps`](https://github.com/jpe-ansible/ansible-collection-apps),
[`AI apps`](https://github.com/jpe-ansible/ansible-collection-ai-apps), and
[`LLM serving`](https://github.com/jpe-ansible/ansible-collection-llm-serving).

- Platform and operations collections:
  [`platform`](https://github.com/jpe-ansible/ansible-collection-platform),
  [`obs`](https://github.com/jpe-ansible/ansible-collection-observability),
  and [`Nautobot`](https://github.com/jpe-ansible/ansible-nautobot).

The full table below is regenerated every week from each repository's own
description and topics, so it never goes stale. (It also never takes a day
off.)

<!-- org-index:start -->
## Repositories

### ai

| Repository | Description |
| --- | --- |
| [ansible-ai-agents](https://github.com/jpe-ansible/ansible-ai-agents) | Ansible collection: defines AI agent roster contracts and reusable Hermes runtime roles. |
| [ansible-collection-ai-apps](https://github.com/jpe-ansible/ansible-collection-ai-apps) | Ansible collection: provides self-hosted AI application services. |
| [ansible-collection-hermes](https://github.com/jpe-ansible/ansible-collection-hermes) | Ansible collection: configures Hermes agent hosts and their egress policies. |
| [ansible-collection-llm-router](https://github.com/jpe-ansible/ansible-collection-llm-router) | Ansible collection: configures an LLM router and its cache. |
| [ansible-collection-llm-serving](https://github.com/jpe-ansible/ansible-collection-llm-serving) | Ansible collection: configures GPU and CPU model serving. |

### cloud

| Repository | Description |
| --- | --- |
| [ansible-collection-ci](https://github.com/jpe-ansible/ansible-collection-ci) | Ansible collection: provides roles for CI runners, agent sandboxes, and build caches. |

### governance

| Repository | Description |
| --- | --- |
| [ansible-secrets-management](https://github.com/jpe-ansible/ansible-secrets-management) | Ansible collection: manages OpenBao secrets, policies, and automated credential rotation. |

### homelab

| Repository | Description |
| --- | --- |
| [ansible-collection-apps](https://github.com/jpe-ansible/ansible-collection-apps) | Ansible collection: provides self-hosted collaboration and dashboard apps. |
| [ansible-collection-observability](https://github.com/jpe-ansible/ansible-collection-observability) | Ansible collection: configures metrics, logs, and status services. |
| [ansible-collection-platform](https://github.com/jpe-ansible/ansible-collection-platform) | Ansible collection: configures base platform services. |
| [ansible-nautobot](https://github.com/jpe-ansible/ansible-nautobot) | Ansible collection: manages Nautobot servers, data synchronization, preflight checks, and drift reporting. |
| [homelab-contracts](https://github.com/jpe-ansible/homelab-contracts) | Versioned JSON Schemas and tools to validate homelab inventory contracts. |

### misc

| Repository | Description |
| --- | --- |
| [ansible-productivity-apps](https://github.com/jpe-ansible/ansible-productivity-apps) | Ansible playbooks: configure productivity apps from declared settings. |

### Other

| Repository | Description |
| --- | --- |
| [ansible-splunk](https://github.com/jpe-ansible/ansible-splunk) | Ansible role for deploying and configuring Splunk Enterprise - includes HEC input, indexes, apps, and multi-disk storage with Doppler secrets integration |
| [ansible-youtrack](https://github.com/jpe-ansible/ansible-youtrack) | Ansible collection for YouTrack configuration |
| [tofu-semaphore](https://github.com/jpe-ansible/tofu-semaphore) | OpenTofu for the Semaphore UI object graph: projects, repositories, inventories, environments, templates, schedules and views. |

### profile

| Repository | Description |
| --- | --- |
| [.agents](https://github.com/jpe-ansible/.agents) | Agent skills and plugins for managing Ansible automation repositories. |
| [.github](https://github.com/jpe-ansible/.github) | Organization profile and community defaults for Ansible automation projects. |

## Archived repositories (0)

_No archived repositories._ <!-- org-index:end -->

## How to use it

Add a collection as a Git source pinned to `v0` in `requirements.yml`.
Collections use the Galaxy namespace `jacobpevans` and FQCNs such as
`jacobpevans.<app>` :

```yaml
collections:
  - name: https://github.com/jpe-ansible/ansible-collection-<app>.git
    type: git
    version: v0
```

Every repository releases with
[release-please](https://github.com/googleapis/release-please). Pin the moving
major tag `v0` to get fixes and features as they land; pin an exact `vX.Y.Z`
tag when you need the same bytes forever.

## Contributing

Issues and pull requests are welcome. Use
[Conventional Commits](https://www.conventionalcommits.org), sign your
commits, and let CI finish before asking for review: every pull request is
linted, tested and reviewed by more than one model before a human signs off.
Found a security problem? Follow
[`SECURITY.md`](https://github.com/JacobPEvans/.github/blob/main/SECURITY.md)
instead of opening an issue.

## The family 👪

| Organization | What it holds |
| --- | --- |
| [JacobPEvans](https://github.com/JacobPEvans) | The front door: shared workflows, org defaults, docs. Commit on in. |
| [JacobPEvans-ai](https://github.com/JacobPEvans-ai) | AI coding-agent tooling, plugins and evals. The robots' workshop. |
| [jpe-ansible](https://github.com/jpe-ansible) | Ansible collections. Playbooks, not play-by-ear. |
| [jpe-opentofu](https://github.com/jpe-opentofu) | OpenTofu and Terraform modules and stacks. Plan twice, apply once. |
| [jpe-nix](https://github.com/jpe-nix) | Composable Nix flakes. Upstream defaults, your choices. |
| [jpe-splunk](https://github.com/jpe-splunk) | Splunk apps and configuration. A well-organized dump. |
| [jpe-cribl](https://github.com/jpe-cribl) | Cribl Stream and Edge packs. Nobody gets Cribl'd. |
| [jpe-siem-observability](https://github.com/jpe-siem-observability) | Dashboards, alert rules and wall displays. We watch the watchers. |
| [jpe-openbao-plugin-secrets](https://github.com/jpe-openbao-plugin-secrets) | OpenBao secrets-engine plugins. Keeping secrets is our Bao-nus. |

Architecture, decisions and how the pieces connect:
[docs.jacobpevans.com](https://docs.jacobpevans.com).

## License

[Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) unless a repository
says otherwise.
