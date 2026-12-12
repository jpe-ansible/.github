# jpe-ansible Collection Standard

> **AI agents:** These rules are deliberate and binding. Read the [Ansible community
> collection requirements](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).
> Never loosen a rule or treat a deviation as precedent. Changing this standard
> requires the operator.

This standard adopts the community requirements in source order. Each quoted
requirement is binding for jpe-ansible collections unless its section is marked
DEVIATION. The requirements page is the source of truth for the full context.

## Enforcement model

- Organization rulesets and repository settings are declared in
  JacobPEvans/tofu-github.
- Collection CI is invoked through the shared
  .github/workflows/_collection-ci.yml workflow in this repository. That
  workflow is added in a separate pull request; collection repositories call
  it rather than carrying their own copy.
- Collection files and source provide the declared metadata, documentation,
  license, changelog, and implementation. CI checks those files where
  supported.
- A policy assigned to rulesets or repository settings is enforced there; a
  policy assigned to CI is enforced by the shared workflow; a policy assigned
  to collection files is reviewed in the collection repository and checked by
  CI where supported.

## Organization branch and merge policy

jpe-ansible uses trunk on main only. There are no develop, release/*, or
hotfix/* branches. Pull requests use squash merge only. Commits are signed,
history is linear, required checks are strict, and no ruleset bypass is
allowed. These are organization rules, not deviations from the community
requirements. The organization rulesets and repository settings declared in
JacobPEvans/tofu-github enforce this policy.

## Keeping informed

### Maintainer announcements

> “To receive important announcements that can affect the collections (for
> example, testing), collection maintainers SHOULD:
>
> - Subscribe to the news-for-maintainers repository.
> - Join the Collection Maintainers & Contributors forum group.”

Collection maintainers should follow maintainer announcements and join the
Forum group when it exists.

Enforcement: maintainer subscriptions and Forum membership.

## Communication and working groups

### Forum tag

> “MUST have a corresponding public tag in the Forum or reuse at least one of
> the existing tags.”

#### DEVIATION: Forum tag pending

The jpe-ansible Forum tag is pending until the operator creates it. Until then,
collection README files must name the intended tag so it can be added when
created. Requirement: [source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: collection README files record the tag; after creation, the public
Forum tag and its association are maintained by the operator.

### Forum group tag association

> “All related tags MUST be associated with the group.”

#### DEVIATION: Forum group pending

The Forum group and its tag association are pending until the operator creates
the group. Requirement: [source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: the group configuration and collection README files.

### Forum group visibility

> “The group MUST be public and free to join by any forum user.”

#### DEVIATION: Forum group visibility pending

The Forum group is pending until the operator creates it. On creation, it must
be public and free to join. Requirement:
[source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: Forum group settings.

### README communication section

> “MUST have a communication section in its README with references to the Forum
> similar to the collection_template README.md.”

Every collection README must have a communication section with Forum references
and explain how to participate.

Enforcement: the collection's README.md, checked during review.

### Get Help forum reference

> “The section MUST contain at least a reference to the Get Help forum
> category, potentially including a tag in the URL.”

Every collection README communication section must link to the Get Help
category.

Enforcement: the collection's README.md, checked during review.

### Forum tag instructions

> “The section MUST contain information on which tags participants should use
> for collection-related topics.”

Every collection README communication section must tell participants which
Forum tag to use.

Enforcement: the collection's README.md, checked during review.

### Forum group reference

> “If the collection has a forum group, the section MUST contain a reference to
> the group.”

When a collection's Forum group exists, its README communication section must
link to it.

Enforcement: the collection's README.md and the Forum group settings.

### Welcoming descriptions

> “Descriptions of the references MUST welcome readers to join and participate.”

Descriptions for Forum links in collection READMEs must invite readers to join
and participate.

Enforcement: the collection's README.md, checked during review.

### Maintainer subscriptions

> “Maintainers of the collection SHOULD be subscribed to all associated tags
> and be members of all associated groups.”

Collection maintainers should follow the collection's Forum tags and join its
Forum group when one exists.

Enforcement: Forum membership and subscriptions.

### GitHub Discussions

> “Unless GitHub discussions are currently used, this feature MUST be disabled
> on the repo.”

Disable GitHub Discussions for collection repositories unless they are
currently used.

Enforcement: repository settings declared in JacobPEvans/tofu-github.

## Collection infrastructure

### Public issue tracker

> “MUST have a publicly available issue tracker that does not require a paid
> level of service to create an account and to create and view issues.”

Public collection repositories use GitHub Issues as the public tracker.

Enforcement: repository settings declared in JacobPEvans/tofu-github.

### Issues enabled for outside reporters

> “MUST have the issue feature enabled in its repository and accept issue
> reports from anyone.”

#### DEVIATION: Public issues and agent tasks

Issues remain enabled on public repositories so outside users can report
collection problems. This does not change where agents file their own work:
agent tasks and follow-ups belong in the private task tracker. Requirement:
[source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: repository settings declared in JacobPEvans/tofu-github; agents
follow the private task-tracker rule.

### Code of Conduct

> “MUST have a Code of Conduct (CoC) compatible with the Community Code of
> Conduct.”

Each collection must provide a Code of Conduct compatible with the Ansible
Community Code of Conduct.

Enforcement: the collection's CODE_OF_CONDUCT.md.

### Code of Conduct link

> “The CoC MUST be linked from the README.md file, or MUST be present or linked
> from the CODE_OF_CONDUCT.md file in the collection root.”

Each collection must link its Code of Conduct from README.md or include it in
the root CODE_OF_CONDUCT.md.

Enforcement: the collection's README.md and CODE_OF_CONDUCT.md.

### Evaluation of a collection-specific Code of Conduct

> “If the collection has its own CoC, it MUST be evaluated by the Diversity and
> Inclusion working group and confirmed as compatible with the Community Code
> of Conduct.”

A collection-specific Code of Conduct must be evaluated and confirmed
compatible before adoption.

Enforcement: the collection's CODE_OF_CONDUCT.md and its review history.

### Galaxy release version

> “MUST be published to Ansible Galaxy with version 1.0.0 or later.”

#### DEVIATION: Galaxy version

Collections remain on 0.x until the operator decides to make a major release.
Agents never cut a major release. Requirement:
[source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: collection galaxy.yml, changelog, and release approval.

### Preserve published artifacts

> “Collection artifacts published on Ansible Galaxy MUST NOT be deleted once
> they appear in any Ansible release, even if it is a pre-release.”

Never delete a collection artifact from Galaxy after it appears in an Ansible
release.

Enforcement: release procedures and Galaxy artifact history.

### Licensing of collection objects

> “MUST contain only objects that follow the Licensing rules.”

Every collection object must follow the licensing requirements below.

Enforcement: collection license files and the license headers and contents of
collection files, reviewed in the collection repository.

### Large files

> “SHOULD NOT contain any large objects (binaries) comparatively to the
> current Galaxy tarball size limit of 20 MB.”

Avoid large binaries in collection repositories and Galaxy artifacts.

Enforcement: collection contents and the CI artifact build.

### Unnecessary files

> “SHOULD NOT contain any unnecessary files such as temporary files.”

Keep temporary and unrelated files out of collection repositories and
artifacts.

Enforcement: collection repository contents and the CI artifact build.

## Python compatibility

### Controller Python support

> “Collections MUST support all eligible controller Python versions in the
> controller environment, unless required libraries do not support these
> Python versions.”

Support every eligible controller Python version except where a required
library cannot support it or the Steering Committee grants an exception.

Enforcement: the collection's meta/runtime.yml, dependency declarations, and
the shared collection CI workflow.

### Document unsupported controller versions

> “The collection MUST document all eligible controller Python versions that
> are not supported in the controller environment.”

Document every unsupported eligible controller version.

Enforcement: the collection's README.md and applicable module or plugin
documentation; CI validates supported metadata where available.

### Other-environment Python support

> “Collections MUST support all eligible controller Python versions in the
> other environment, unless required libraries do not support these Python
> versions.”

Support every eligible target Python version except where a required library
cannot support it or the Steering Committee grants an exception.

Enforcement: collection source, dependency declarations, and the shared
collection CI workflow.

### Document unsupported target versions

> “The collection MUST document all eligible target Python versions that are
> not supported in the other environment.”

Document every unsupported eligible target version.

Enforcement: the collection's README.md and applicable module or plugin
documentation.

### Announce Python support removal

> “SHOULD announce it under the deprecated features section in its changelog in
> previous versions before the support is dropped.”

Announce a planned Python support removal in an earlier changelog's
deprecated-features section.

Enforcement: the collection's changelog files.

### Major release for Python support removal

> “MUST release a major version that actually drops the support.”

Dropping Python support is a breaking change and requires a major release.

Enforcement: the collection's changelog and version policy; release approval.

### README Python version support

> “If your collection does not support all eligible controller/target Python
> versions, you MUST document which versions it supports in the README.”

When support is narrower than the eligible set, list the supported versions in
the collection README.

Enforcement: the collection's README.md.

### Per-plugin Python version support

> “If most of your collection supports the same Python versions as ansible-core,
> but some modules and plugins do not, you MUST include the supported Python
> versions in the documentation for those modules and plugins.”

Document differing Python support beside the affected modules and plugins.

Enforcement: their DOCUMENTATION blocks and generated documentation.

## Utilities

### Private utility names and documentation

> “module_utils and plugin_utils can be marked for only internal use in the
> collection, but they MUST document this and MUST use a leading underscore
> for file names.”

Internal-only utilities must be documented as private and use a leading
underscore in their filenames.

Enforcement: collection utility files and their documentation; CI checks
applicable sanity rules.

### Making a public utility private

> “If you change a utility in module_utils from public to private, you are
> making a breaking change. If you do this, you must release a new major
> version of your collection.”

Changing a public module utility to private requires a major release.

Enforcement: collection changelog and version policy; release approval.

## Repository structure

### galaxy.yml tags

> “The tags field MUST be set.”

Every collection's galaxy.yml must set tags.

Enforcement: the collection's galaxy.yml and the shared collection CI workflow.

### Collection dependency rules

> “Collection dependencies MUST meet a set of rules.”

Collection dependencies must comply with the requirements in Collection
Dependencies below.

Enforcement: the collection's galaxy.yml and the shared collection CI workflow.

### Approval before splitting a collection

> “If you plan to split up your collection, the new collection MUST be approved
> for inclusion before the smaller collections replace the larger in Ansible.”

Obtain inclusion approval before replacing an existing collection with split
collections in Ansible.

Enforcement: collection repository and inclusion approval records.

### Application for collection dependencies

> “If you plan to add other collections as dependencies, they MUST run through
> the formal application process.”

Submit proposed collection dependencies through the formal application
process before adding them.

Enforcement: collection galaxy.yml and application records.

### Root README

> “Your collection repository MUST have a README.md in the root of the
> collection.”

Every collection repository must include a root README.md.

Enforcement: collection repository contents and the shared collection CI
workflow.

### Minimum ansible-core version

> “The meta/runtime.yml MUST define the minimum version of ansible-core which
> this collection works with using the requires_ansible field.”

Set requires_ansible in meta/runtime.yml to the minimum supported ansible-core
version.

Enforcement: the collection's meta/runtime.yml and the shared collection CI
workflow.

### Execution-environment package requirements

> “They SHOULD be listed in corresponding files under the meta directory,
> specified in meta/execution-environment.yml, and verified.”

List controller-side Python and system package requirements under meta and
verify them when the collection has such requirements.

Enforcement: collection meta files and the shared collection CI workflow.

### Execution-environment version constraints

> “The entries in the file SHOULD NOT have a version cap or be fixed.”

Use no version limit or a lower bound for execution-environment dependencies;
do not set an upper cap or exact version.

Enforcement: meta/execution-environment.yml and the shared collection CI
workflow.

### Plugin directory types

> “Collections MUST only use the directories specified below in the plugins/
> directory and only for the purposes listed.”

Use only the plugin directories recognized by ansible-core or the documented
plugin_utils and sub_plugins purposes.

Enforcement: collection plugins/ contents and the shared collection CI
workflow.

### Files used by public collection content

> “Collections MUST not use files outside meta/, plugins/, roles/ and
> playbooks/ in any plugin, role, or playbook that can be called by FQCN, used
> from other collections, or used from user playbooks and roles.”

Externally callable collection content may rely only on files under meta/,
plugins/, roles/, and playbooks/.

Enforcement: collection source and the shared collection CI workflow.

### Installed collection contents

> “A collection MUST work if every file or directory is deleted from the
> installed collection except those four directories and their contents.”

Verify that installed public content works with only meta/, plugins/, roles/,
and playbooks/ present.

Enforcement: collection source and CI installation tests.

## Documentation requirements

### Links and formatting macros

> “Collections MUST use links and formatting macros.”

Collection documentation must use the links and formatting macros required by
Ansible collection documentation.

Enforcement: collection documentation and shared collection CI sanity checks.

### Contributor guidelines

> “Collections SHOULD have contributor guidelines in the CONTRIBUTING.md or
> README.md file.”

Provide contributor guidance in CONTRIBUTING.md or README.md.

Enforcement: collection documentation.

### DOCUMENTATION blocks

> “All modules and plugins MUST include a DOCUMENTATION block.”

Every module and plugin must include a DOCUMENTATION block.

Enforcement: collection plugin source and the shared collection CI workflow.

### EXAMPLES blocks

> “All modules and plugins MUST include an EXAMPLES block (except where not
> relevant for the plugin type).”

Every module and plugin must include an EXAMPLES block unless it is not
relevant to that plugin type.

Enforcement: collection plugin source and the shared collection CI workflow.

### Fully qualified collection names

> “MUST use FQCNs when referring to modules, plugins and documentation
> fragments inside and outside the collection including ansible.builtin. for
> ansible-core.”

Use FQCNs for references to modules, plugins, and documentation fragments,
including ansible.builtin names.

Enforcement: collection documentation and source; shared collection CI sanity
checks.

### RETURN blocks

> “MUST include a RETURN block for modules and other plugins that return data.”

Include a RETURN block wherever a module or plugin returns data.

Enforcement: collection plugin source and the shared collection CI workflow.

### version_added for new content

> “MUST include the version_added field when adding new content to an existing
> collection for entities that support it.”

Set version_added when adding supported entities to an existing collection.

Enforcement: collection plugin source and the shared collection CI workflow.

### version_added value

> “The version_added field for objects in a collection MUST refer to the
> version of the collection in which the options were added – NOT the version
> of Ansible or ansible-core.”

Use the collection release version in version_added.

Enforcement: collection plugin source and the shared collection CI workflow.

### version_added_collection

> “If, for some reason, you need to specify version numbers of Ansible or
> another collection, you MUST also provide version_added_collection:
> collection_name.”

When documenting an Ansible or other collection version, also set
version_added_collection.

Enforcement: collection plugin source and the shared collection CI workflow.

## Contributor workflow

### Changelog format

> “Collections MUST include a changelog in the correct format.”

Every collection must include a correctly formatted changelog.

Enforcement: collection changelog files and the shared collection CI workflow.

### Semantic versioning

> “Collections MUST adhere to the Semantic versioning conventions.”

Collection releases must follow Semantic Versioning, subject to the explicit
0.x deviation above.

Enforcement: galaxy.yml, changelog files, and release approval.

### Semantic versioning in README

> “MUST have this information in its README.md file in the collection root
> directory.”

Explain the collection's Semantic Versioning policy in its root README.md.

Enforcement: the collection's README.md.

### Changelog categories

> “MUST have changelog entries under correct categories (Major changes, Minor
> changes, Bugfixes, and so on).”

Place each changelog entry under the correct release category.

Enforcement: collection changelog files and the shared collection CI workflow.

### Backward compatibility

> “Collections MUST preserve backward compatibility.”

Keep compatible behavior across releases. Patch releases contain fixes only;
minor releases may add features and deprecations but preserve existing behavior;
breaking changes require a major release. When included in Ansible, each Ansible
minor series keeps the collection major version constant, and that collection
major line receives bug fixes while the Ansible series is produced. A new
collection major is included with the next Ansible major release.

Enforcement: collection source, changelog entries, and version policy.

### Patch releases

> “You can fix bugs in patch releases, but you MUST NOT add new features or
> deprecate things.”

Patch releases may fix bugs but must not add features or deprecations.

Enforcement: collection changelog and release review.

### Minor releases

> “You can add new features and deprecate things in minor releases but you MUST
> NOT remove things or change the behavior of existing features.”

Minor releases may add features and deprecations but must not remove content or
change existing behavior.

Enforcement: collection source, changelog, and release review.

### Breaking changes

> “You can only remove things or make breaking changes in major releases.”

Only a major release may remove content or make a breaking change.

Enforcement: collection source, changelog, and release approval.

### Release and deprecation policy

> “The collection SHOULD make its policy of releasing and deprecation available
> to contributors and users in some way.”

Publish each collection's release and deprecation policy for contributors and
users.

Enforcement: the collection's README.md or contributor documentation.

## Naming

### Collection repository names

> “For collections under the ansible-collections GitHub organization the
> repository SHOULD be named NAMESPACE.COLLECTION.”

Use a compact, clear namespace.collection name. Corporate collections may use
COMPANY_NAME.PRODUCT_NAME; avoid unnecessarily long or repeated names.

Enforcement: collection repository names and namespace metadata.

### Information modules

> “Modules that only gather and return information MUST be named
> &lt;something&gt;_info.”

Name information-gathering modules with the _info suffix.

Enforcement: collection module filenames and their DOCUMENTATION blocks; CI
checks applicable sanity rules.

### Facts modules

> “Modules that gather and return ansible_facts MUST be named
> &lt;something&gt;_facts and MUST NOT return anything but facts.”

Name fact-gathering modules with the _facts suffix and return only facts.

Enforcement: collection module source and documentation; CI checks applicable
sanity rules.

## Collection licensing

### GPL-compatible free software license

> “The content that MUST be licensed with a free software license that is
> compatible with the GPL-3.0-or-later”

Use a GPL-3.0-or-later-compatible free software license for modules/,
module_utils/, eligible code outside plugins/, and non-code content as
specified by the source requirements.

Enforcement: collection license files and source headers.

### Accepted license compatibility

> “To be allowed, the license MUST be considered open source and compatible
> with GPL-3.0-or-later on both: the gnu.org license list and the Debian Free
> Software Guidelines.”

Use only licenses accepted by both the GNU license list and Debian Free
Software Guidelines when the source requires GPL compatibility.

Enforcement: collection license files and source headers.

### GPL-3.0-or-later plugin code

> “All other code in the plugins/ directory except code under the modules/ and
> module_utils/ directories MUST be licensed with the GPL-3.0-or-later.”

License plugin code outside modules/ and module_utils/ as GPL-3.0-or-later.

Enforcement: collection license files and source headers.

### Code importing GPL-licensed code

> “The content that MUST be licensed with the GPL-3.0-or-later:
> Code outside plugins/: if it imports any other code that is licensed under
> GPL-3.0-or-later.”

Code outside plugins/ that imports GPL-3.0-or-later code must also use
GPL-3.0-or-later.

Enforcement: collection license files and source imports.

## Contributor License Agreements

### Contributor agreements

> “Collections MUST NOT require community contributors to sign any type of
> contributor license agreement (CLA) other than the Developer Certificate of
> Origin (DCO) or similar agreements that only require confirming the
> provenance of contributions.”

Do not require a CLA other than the DCO or an agreement limited to confirming
contribution provenance.

Enforcement: contribution policy files in the collection repository.

## Repository management

### Public Git repository

> “Every collection MUST have a public Git repository.”

Keep each collection's source in a public Git repository.

Enforcement: organization repository settings declared in JacobPEvans/tofu-github.

### Tag releases

> “Releases of the collection MUST be tagged in its repository.”

Tag every collection release in its Git repository.

Enforcement: collection release records and Git tags.

### Create release tags with Git

> “The git utility with the tag argument MUST be used to tag the releases.”

Create release tags with Git's tag command.

Enforcement: collection release procedure and Git tag history.

### Release tag names

> “The tag name MUST exactly match the Galaxy version number.”

#### DEVIATION: Release tag policy

Release tags match the Galaxy version exactly, such as 0.1.1. A floating v&lt;major&gt;
tag is also maintained for internal consumers that pin by Git; it is not a
release tag. Existing v0.1.x-style tags remain because history is never
rewritten. Requirement: [source](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/collection_requirements.html).

Enforcement: release procedure, Galaxy version, and Git tag history.

### Consistent tag format

> “Tag names MUST have a consistent format from release to release.”

Keep release tag formats consistent. The floating v&lt;major&gt; consumer tag is
separate from release tags.

Enforcement: Git tag history and the collection release procedure.

### Build from tagged sources

> “Collection artifacts released to Galaxy MUST be built from the sources that
> are tagged in the collection’s Git repository as that release.”

Build every Galaxy artifact from the exact Git release tag.

Enforcement: the shared collection CI and release workflow.

### Document build changes

> “Any changes made during the build process MUST be clearly documented so the
> collection artifact can be reproduced.”

Document all build-time changes so released artifacts can be reproduced.

Enforcement: collection build files and release records.

## Branch name and configuration

### Default branch

> “All new repositories MUST have main as the default branch.”

Use main as the default branch for every collection repository.

Enforcement: organization rulesets and repository settings declared in
JacobPEvans/tofu-github.

### Disallow merge commits

> “Pull Requests settings MUST disallow merge commits.”

Allow squash merge only; disable merge commits and rebase merge.

Enforcement: repository settings declared in JacobPEvans/tofu-github.

### Linear history

> “Branch protection rules that MUST be enabled for all release branches:
> Require linear history.”

Require linear history on main.

Enforcement: organization rulesets declared in JacobPEvans/tofu-github.

### No ruleset bypass

> “Branch protection rules that MUST be enabled for all release branches:
> Do not allow bypassing the above settings.”

Do not permit bypass of required branch protections or checks.

Enforcement: organization rulesets declared in JacobPEvans/tofu-github.

## CI testing

### Sanity tests for supported ansible-core versions

> “You MUST run the ansible-test sanity command against each of the currently
> supported major feature releases of ansible-core.”

Run ansible-test sanity against every supported ansible-core feature release,
including any EOL release the collection still supports.

Enforcement: the shared collection CI workflow.

### Equivalent of sanity --docker

> “Collections MUST run an equivalent of the ansible-test sanity --docker
> command.”

Run ansible-test sanity in the Docker-equivalent environment.

Enforcement: the shared collection CI workflow.

### Compile and import tests without Docker

> “If they do not use --docker, they must make sure that all tests run, in
> particular the compile and import tests (which should run for all supported
> Python versions).”

When Docker is not used, run all tests, including compile and import tests, for
every supported Python version.

Enforcement: the shared collection CI workflow.

### Sanity test results

> “The sanity tests MUST pass.”

All sanity tests must pass.

Enforcement: the shared collection CI workflow and strict required checks.

### Sanity ignore guidance

> “You SHOULD avoid adding entries to the test/sanity/ignore*.txt files to get
> your tests to pass”

Avoid sanity ignores; fix the issue instead.

Enforcement: collection ignore files and CI review.

### Prohibited sanity ignores

> “You MUST NOT ignore the following validations. They MUST be fixed and
> removed from the files before approval”

Never ignore these validations: validate-modules:doc-choices-do-not-match-spec,
validate-modules:doc-default-does-not-match-spec, validate-modules:doc-missing-type, validate-modules:doc-required-mismatch,
validate-modules:mutually_exclusive-unknown, validate-modules:no-log-needed, validate-modules:nonexistent-parameter-documented,
validate-modules:parameter-list-no-elements, and validate-modules:parameter-type-not-in-doc.

Enforcement: the shared collection CI workflow and collection ignore files.

### Restricted undocumented-parameter ignores

> “validate-modules:undocumented-parameter: this MUST only be ignored in one
> of these two cases”

Ignore undocumented-parameter only for a deprecated or removed dangerous
parameter with a user warning, or for parameters used only to pass data from an
accompanying action plugin.

Enforcement: collection ignore files and the shared collection CI workflow.

### Justify every ignore

> “All entries in ignore-*.txt files MUST have a justification in a comment in
> the files for each entry.”

Give each ignore entry its own explanatory comment.

Enforcement: collection ignore files and the shared collection CI workflow.

### Run other CI checks across supported versions

> “You MUST run all other CI checks that you have in your collection against
> each of the currently supported major feature versions of ansible-core and
> its EOL versions that the collection supports if any.”

Run integration, unit, and other collection CI checks across each supported
ansible-core version, including supported EOL versions.

Enforcement: the shared collection CI workflow.

### Test devel or milestone

> “You MUST also run them against the devel or milestone branch of ansible-core
> in every PR or on a scheduled basis of at least once per week.”

Run checks against devel or a milestone on every pull request or at least
weekly.

Enforcement: the shared collection CI workflow.

### CI on every pull request

> “All CI tests MUST run against every pull request”

Run every collection CI test on every pull request. Required checks are strict
and must pass before merge.

Enforcement: the shared collection CI workflow and organization rulesets.

### Sanity on release commits

> “At least sanity tests MUST run against a commit that releases the
> collection; if they do not pass, the collection will NOT be released.”

Run sanity tests against the release commit; do not release when they fail.

Enforcement: the shared collection CI and release workflow.

### Integration and unit tests before release

> “If the collection has integration/unit tests, they SHOULD run too; if they do
> not pass, the errors SHOULD be analyzed to decide whether they should block
> the release or not.”

Run available integration and unit tests for a release and analyze failures
before deciding whether to block it.

Enforcement: the shared collection CI and release workflow.

### Regular CI runs

> “All CI tests MUST run regularly (nightly, or at least once per week)”

Run the full collection CI suite nightly or at least weekly and check its
results regularly.

Enforcement: the shared collection CI workflow and its scheduled runs.

## Development conventions

### Module conventions

> “All modules in your collection MUST satisfy all the requirements listed in
> the Conventions, tips, and pitfalls.”

Follow Ansible's module conventions.

Enforcement: collection module source and the shared collection CI workflow.

### Module idempotency

> “All modules MUST satisfy the concept of idempotency”

Repeated runs with the same inputs must not make further system changes.

Enforcement: collection module implementation and tests in the shared
collection CI workflow.

### Information and facts module design

> “MUST NOT query information using special state option values like get, list,
> query, or info - create new `_info` or `_facts` modules instead”

Use dedicated `_info` or `_facts` modules instead of special state values for
queries.

Enforcement: collection module source, names, documentation, and CI.

### check_mode support

> “check_mode MUST be supported by all `*_info` and `*_facts` modules”

Support check_mode in every `*_info` and `*_facts` module.

Enforcement: collection module source and the shared collection CI workflow.

## Collection dependencies

### Dependencies within the Ansible package

> “The collection MUST NOT depend on collections not included in the ansible
> package.”

Do not depend on collections outside the Ansible package.

Enforcement: collection galaxy.yml and the shared collection CI workflow.

### Publish dependencies on Galaxy

> “Collection dependencies MUST be published on Galaxy.”

Publish every collection dependency on Ansible Galaxy.

Enforcement: collection galaxy.yml and dependency resolution in the shared
collection CI workflow.

### Dependency lower bound

> “Collection dependencies MUST have a lower bound on the version which is at
> least 1.0.0.”

Use stable dependency lower bounds of at least 1.0.0. Do not depend on 0.x.y
versions.

Enforcement: collection galaxy.yml and the shared collection CI workflow.

### Valid dependency set

> “The dependencies between collections included in Ansible MUST be valid.”

Keep dependencies valid as a set. Pin or partially increment versions when
necessary to prevent an invalid combination.

Enforcement: collection galaxy.yml and the shared collection CI workflow.

### Test dependency main branches

> “We strongly suggest that collections also test against the main branches of
> their dependencies”

Test dependency main branches when practical to detect incompatibilities
early.

Enforcement: the shared collection CI workflow.

### Dependencies allowed for included collections

> “Collections included in Ansible MUST NOT depend on other collections except
> if they satisfy one of the following cases”

For collections included in Ansible, dependencies must satisfy the source's
allowed loose-version or Steering Committee exception cases.

Enforcement: collection galaxy.yml and inclusion review.

## DRY collection CI

Each collection repository must keep its CI workflow as a thin caller of this
repository's shared .github/workflows/_collection-ci.yml workflow. Never copy
workflow logic into a collection repository. Shared values such as version
matrices and test settings are parameters to the shared workflow, not repeated
literals in callers.

Enforcement: the shared workflow in this repository, collection workflow
callers, and organization rulesets for required checks.
