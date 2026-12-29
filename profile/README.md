# jpe-ansible

Public Ansible collections and playbooks for agent runtime, application
services, infrastructure operations, and integrations.

Documentation: [docs.jacobpevans.com](https://docs.jacobpevans.com).

<!-- org-index:start -->

## Groups

Every repository, state, deployment, secret, dashboard, alert and page belongs to exactly one of these groups.
The list has [one source](https://github.com/jpe-ansible/homelab-contracts/blob/v5/schemas/groups-v1.json).

| Group | What belongs to it | Here |
| --- | --- | --- |
| [Proxmox](https://github.com/topics/group-proxmox) | Proxmox nodes, their hardware, guest images and templates, and remote consoles | 1 |
| [Networking](https://github.com/topics/group-networking) | Switches, access points, routing, name service, web entrances and mail relay | 3 |
| [Security](https://github.com/topics/group-security) | The secret store, sign-in, certificates, and who may read or change what | 1 |
| [Database](https://github.com/topics/group-database) | Shared database clusters, key-value stores and vector stores | 2 |
| [Storage](https://github.com/topics/group-storage) | Pools and drives, object storage, backup servers and archives | 2 |
| [CI/CD](https://github.com/topics/group-cicd) | GitHub settings, shared workflows, runners, deployment tools, registries and caches | 4 |
| [Observability](https://github.com/topics/group-observability) | Logs, metrics, traces, alerts, status pages and dashboards | 3 |
| [Productivity](https://github.com/topics/group-productivity) | Apps that track work, incidents and things, home pages and notifications | 4 |
| [LLM](https://github.com/topics/group-llm) | What runs a language model or leads to one: serving, router, gateways, chat, evals | 3 |
| [Hermes](https://github.com/topics/group-hermes) | Hermes agents, their web page and their memory | 3 |
| [Agents](https://github.com/topics/group-agents) | Coding agents, their sandboxes, instructions, skills and plugins | 5 |
| [Automation](https://github.com/topics/group-automation) | Workflow builders such as n8n, and what reads documents and web pages for them | 2 |
| [Media](https://github.com/topics/group-media) | Film, music, books and photos | 1 |
| [Smart home](https://github.com/topics/group-smarthome) | Home automation, voice, lights and printing | 2 |
| [Business](https://github.com/topics/group-business) | Apps that run a business, such as customer records and trading | 3 |
| [Workstation](https://github.com/topics/group-workstation) | Macs, Windows desktops and their Nix configuration | 1 |

## Repositories

### Proxmox

- [ansible-collection-proxmox](https://github.com/jpe-ansible/ansible-collection-proxmox): Ansible collection that configures, checks and upgrades Proxmox VE
  nodes

### Networking

- [ansible-collection-platform](https://github.com/jpe-ansible/ansible-collection-platform): Ansible collection: configures base platform services.
- [ansible-nautobot](https://github.com/jpe-ansible/ansible-nautobot): Ansible collection: manages Nautobot servers, data synchronization, preflight checks,
  and drift reporting.
- [ansible-networking](https://github.com/jpe-ansible/ansible-networking): Ansible configuration for homelab networking services, consuming the published
  inventory

### Security

- [ansible-secrets-management](https://github.com/jpe-ansible/ansible-secrets-management): Ansible collection: manages OpenBao secrets, policies, and
  automated credential rotation.

### Database

- [ansible-collection-qdrant](https://github.com/jpe-ansible/ansible-collection-qdrant): Ansible collection that installs and configures the Qdrant vector
  database
- [ansible-database](https://github.com/jpe-ansible/ansible-database): Ansible configuration for homelab databases, consuming the published inventory

### Storage

- [ansible-collection-storage](https://github.com/jpe-ansible/ansible-collection-storage): Ansible collection for ZFS pools, snapshots, replication, network
  shares and Proxmox VE backup jobs
- [ansible-storage](https://github.com/jpe-ansible/ansible-storage): Ansible configuration for homelab object storage and backups, consuming the published
  inventory

### CI/CD

- [.github](https://github.com/jpe-ansible/.github): Organization profile and community defaults for Ansible automation projects.
- [ansible-cicd](https://github.com/jpe-ansible/ansible-cicd): Ansible configuration for homelab CI/CD services, consuming the published inventory
- [ansible-collection-ci](https://github.com/jpe-ansible/ansible-collection-ci): Ansible collection: provides roles for CI runners, agent sandboxes, and build
  caches.
- [homelab-contracts](https://github.com/jpe-ansible/homelab-contracts): Versioned JSON Schemas and tools to validate homelab inventory contracts.

### Observability

- [ansible-collection-observability](https://github.com/jpe-ansible/ansible-collection-observability): Ansible collection: configures metrics, logs, and
  status services.
- [ansible-observability](https://github.com/jpe-ansible/ansible-observability): Ansible configuration for homelab observability services, consuming the
  published inventory
- [ansible-splunk](https://github.com/jpe-ansible/ansible-splunk): Ansible role for deploying and configuring Splunk Enterprise - includes HEC input, indexes,
  apps, and multi-disk storage with Doppler secrets integration

### Productivity

- [ansible-collection-apps](https://github.com/jpe-ansible/ansible-collection-apps): Ansible collection: provides self-hosted collaboration and dashboard
  apps.
- [ansible-collection-homebox](https://github.com/jpe-ansible/ansible-collection-homebox): Ansible collection that installs and configures the Homebox
  inventory app
- [ansible-productivity](https://github.com/jpe-ansible/ansible-productivity): Ansible playbooks: configure productivity apps from declared settings.
- [ansible-youtrack](https://github.com/jpe-ansible/ansible-youtrack): Ansible collection for YouTrack configuration

### LLM

- [ansible-collection-llm-router](https://github.com/jpe-ansible/ansible-collection-llm-router): Ansible collection: configures an LLM router and its cache.
- [ansible-collection-llm-serving](https://github.com/jpe-ansible/ansible-collection-llm-serving): Ansible collection: configures GPU and CPU model serving.
- [ansible-llm](https://github.com/jpe-ansible/ansible-llm): Ansible configuration for homelab model serving and routing, consuming the published inventory

### Hermes

- [ansible-ai-agents](https://github.com/jpe-ansible/ansible-ai-agents): Ansible collection: defines AI agent roster contracts and reusable Hermes runtime
  roles.
- [ansible-collection-hermes](https://github.com/jpe-ansible/ansible-collection-hermes): Ansible collection that deploys the Hermes agent, its web UI
  container and the Fabric watchdog
- [ansible-hermes](https://github.com/jpe-ansible/ansible-hermes): Ansible configuration for the homelab Hermes agents, consuming the published inventory

### Agents

- [agent-skills](https://github.com/jpe-ansible/agent-skills): Agent skills for Ansible roles, collections, Molecule tests and Semaphore runs, for Claude Code
  and Codex.
- [ansible-agents](https://github.com/jpe-ansible/ansible-agents): Ansible configuration for homelab coding agents and their sandboxes, consuming the
  published inventory
- [ansible-collection-agent-sandbox](https://github.com/jpe-ansible/ansible-collection-agent-sandbox): Ansible collection that installs and configures the
  agent sandbox host.
- [ansible-collection-hatchet](https://github.com/jpe-ansible/ansible-collection-hatchet): Ansible collection that installs and configures the Hatchet
  workflow engine.
- [ansible-collection-openhands](https://github.com/jpe-ansible/ansible-collection-openhands): Ansible collection that installs and configures OpenHands.

### Automation

- [ansible-automation](https://github.com/jpe-ansible/ansible-automation): Ansible configuration for homelab workflow automation: Dify, Langflow, LangGraph,
  n8n and their helpers
- [ansible-collection-ai-apps](https://github.com/jpe-ansible/ansible-collection-ai-apps): Ansible collection: provides self-hosted AI application services.

### Media

- [ansible-collection-audiobookshelf](https://github.com/jpe-ansible/ansible-collection-audiobookshelf): Ansible collection that installs and configures the
  Audiobookshelf audiobook and podcast server

### Smart home

- [ansible-collection-home-assistant](https://github.com/jpe-ansible/ansible-collection-home-assistant): Ansible collection that deploys Home Assistant
  Container and its companion services
- [ansible-smarthome](https://github.com/jpe-ansible/ansible-smarthome): Ansible configuration for the home-automation services, consuming the published
  inventory

### Business

- [ansible-business](https://github.com/jpe-ansible/ansible-business): Ansible configuration for homelab business applications, consuming the published
  inventory
- [ansible-collection-ai-trader](https://github.com/jpe-ansible/ansible-collection-ai-trader): Ansible collection that installs and configures AI-Trader
- [ansible-collection-twenty](https://github.com/jpe-ansible/ansible-collection-twenty): Ansible collection that installs and configures Twenty CRM

### Workstation

- [ansible-workstation](https://github.com/jpe-ansible/ansible-workstation): Ansible configuration for homelab workstations, consuming the published inventory

## Archived repositories (2)

### Other (archived)

- [ansible-homelab-ai](https://github.com/jpe-ansible/ansible-homelab-ai): Ansible configuration for homelab AI services, consuming the published inventory.
- [tofu-semaphore](https://github.com/jpe-ansible/tofu-semaphore): OpenTofu for the Semaphore UI object graph: projects, repositories, inventories,
  environments, templates, schedules and views.

<!-- org-index:end -->
