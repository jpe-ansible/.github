# Changelog

## [0.11.1](https://github.com/jpe-ansible/.github/compare/v0.11.0...v0.11.1) (2027-01-02)


### Bug Fixes

* **precommit:** keep the dev shell's Python path out of ansible-lint ([#101](https://github.com/jpe-ansible/.github/issues/101)) ([3aabc57](https://github.com/jpe-ansible/.github/commit/3aabc573200400048d35fcb377a7c6be70f5af4c))

## [0.11.0](https://github.com/jpe-ansible/.github/compare/v0.10.0...v0.11.0) (2026-12-27)


### Features

* **ci:** install collections with the shared action in lint, molecule and caller tests ([#97](https://github.com/jpe-ansible/.github/issues/97)) ([23df8be](https://github.com/jpe-ansible/.github/commit/23df8becbe714bf19b183468cb9c4b3868b52a50))

## [0.10.0](https://github.com/jpe-ansible/.github/compare/v0.9.3...v0.10.0) (2026-12-26)


### Features

* **renovate:** track galaxy source pins ([#94](https://github.com/jpe-ansible/.github/issues/94)) ([0a2dfc5](https://github.com/jpe-ansible/.github/commit/0a2dfc5ef90f04b841bcbadf42461a93055d3fa6))

## [0.9.3](https://github.com/jpe-ansible/.github/compare/v0.9.2...v0.9.3) (2026-12-26)


### Bug Fixes

* **ci:** use cached Galaxy collections offline ([#92](https://github.com/jpe-ansible/.github/issues/92)) ([e216332](https://github.com/jpe-ansible/.github/commit/e2163326d9463db97ecec9cc88c409043283c046))

## [0.9.2](https://github.com/jpe-ansible/.github/compare/v0.9.1...v0.9.2) (2026-12-26)


### Bug Fixes

* **molecule:** reload cached collections when a moving tag changes ([#90](https://github.com/jpe-ansible/.github/issues/90)) ([afb2070](https://github.com/jpe-ansible/.github/commit/afb207054b1f53a6f2f9ea7aa140849eab99f65d))

## [0.9.1](https://github.com/jpe-ansible/.github/compare/v0.9.0...v0.9.1) (2026-12-26)


### Performance

* **molecule:** send each task through one container call ([#88](https://github.com/jpe-ansible/.github/issues/88)) ([2fd1ae5](https://github.com/jpe-ansible/.github/commit/2fd1ae5a568dd97a9afb5e2ff4c691fab8b3073a))

## [0.9.0](https://github.com/jpe-ansible/.github/compare/v0.8.0...v0.9.0) (2026-12-25)


### Features

* **ci:** run the full suite at night and save the caches there ([#84](https://github.com/jpe-ansible/.github/issues/84)) ([a10a3c2](https://github.com/jpe-ansible/.github/commit/a10a3c2c1f462920415d2d51c05e0ccac6744589))

## [0.8.0](https://github.com/jpe-ansible/.github/compare/v0.7.0...v0.8.0) (2026-12-24)


### Features

* **ci:** compare every collection with its target branch ([#80](https://github.com/jpe-ansible/.github/issues/80)) ([8b23642](https://github.com/jpe-ansible/.github/commit/8b23642f8d5c666e16256f2d2bc05c6a3b8bf073))

## [0.7.0](https://github.com/jpe-ansible/.github/compare/v0.6.1...v0.7.0) (2026-12-24)


### Features

* **ci:** stop new findings in collection content ([#78](https://github.com/jpe-ansible/.github/issues/78)) ([8e86513](https://github.com/jpe-ansible/.github/commit/8e86513f54a55850691c662f3103697f164c21d0))

## [0.6.1](https://github.com/jpe-ansible/.github/compare/v0.6.0...v0.6.1) (2026-12-24)


### Bug Fixes

* **ci:** set job limits from measured times ([#75](https://github.com/jpe-ansible/.github/issues/75)) ([412c849](https://github.com/jpe-ansible/.github/commit/412c84906c9edbf6e7a358291ed8ca84e7205b78))

## [0.6.0](https://github.com/jpe-ansible/.github/compare/v0.5.0...v0.6.0) (2026-12-22)


### Features

* **ci:** run the Ansible lint from one hook file ([#73](https://github.com/jpe-ansible/.github/issues/73)) ([5b88b7c](https://github.com/jpe-ansible/.github/commit/5b88b7cac866f3f7599c087f6c86da6b33cdd426))

## [0.5.0](https://github.com/jpe-ansible/.github/compare/v0.4.1...v0.5.0) (2026-12-22)


### Features

* **policy:** inherit the agent package rules ([#71](https://github.com/jpe-ansible/.github/issues/71)) ([631d79e](https://github.com/jpe-ansible/.github/commit/631d79ed91b21a70d6df8dbe5027c7f9dd79db13))

## [0.4.1](https://github.com/jpe-ansible/.github/compare/v0.4.0...v0.4.1) (2026-12-21)


### Performance

* **ci:** install only the Galaxy collections that changed ([#69](https://github.com/jpe-ansible/.github/issues/69)) ([321e8e0](https://github.com/jpe-ansible/.github/commit/321e8e03fe23f2bcc7d4b3c574a16dcafe8989ca))

## [0.4.0](https://github.com/jpe-ansible/.github/compare/v0.3.4...v0.4.0) (2026-12-21)


### Features

* **ci:** let callers choose the ansible-lint runner ([#67](https://github.com/jpe-ansible/.github/issues/67)) ([0c9e6eb](https://github.com/jpe-ansible/.github/commit/0c9e6eb3a59bd887931bebb2be3c8f44b1545509))

## [0.3.4](https://github.com/jpe-ansible/.github/compare/v0.3.3...v0.3.4) (2026-12-19)


### Bug Fixes

* **ci:** run the caller repository tests on Python 3.13 ([#65](https://github.com/jpe-ansible/.github/issues/65)) ([1828f36](https://github.com/jpe-ansible/.github/commit/1828f366a4a19156c45dd5b9275760dd31c9c459))

## [0.3.3](https://github.com/jpe-ansible/.github/compare/v0.3.2...v0.3.3) (2026-12-19)


### Bug Fixes

* **ci:** run the OpenHands review from the v4 line ([#61](https://github.com/jpe-ansible/.github/issues/61)) ([9f24907](https://github.com/jpe-ansible/.github/commit/9f24907a418b91eb107c01a9afa398a96b9d16f1))

## [0.3.2](https://github.com/jpe-ansible/.github/compare/v0.3.1...v0.3.2) (2026-12-19)


### Bug Fixes

* **profile:** put the repository index between the generator markers ([#58](https://github.com/jpe-ansible/.github/issues/58)) ([859da7f](https://github.com/jpe-ansible/.github/commit/859da7f8d6b1b2589bc3108218c9aa97b94894dd))

## [0.3.1](https://github.com/jpe-ansible/.github/compare/v0.3.0...v0.3.1) (2026-12-13)


### Bug Fixes

* **ci:** set up Python 3.13 for caller repository test commands ([#54](https://github.com/jpe-ansible/.github/issues/54)) ([58aaccc](https://github.com/jpe-ansible/.github/commit/58aaccc790660db369d10f1dfe79bd728ca5b560))

## [0.3.0](https://github.com/jpe-ansible/.github/compare/v0.2.0...v0.3.0) (2026-12-13)


### Features

* **ci:** define every Ansible CI job in jpe-ansible/.github ([#52](https://github.com/jpe-ansible/.github/issues/52)) ([f4381d5](https://github.com/jpe-ansible/.github/commit/f4381d50c83907ffc4b58d7b1cf1dc6d6f66a166))

## [0.2.0](https://github.com/jpe-ansible/.github/compare/v0.1.0...v0.2.0) (2026-12-12)


### Features

* **ci:** add the agent platform conformance workflow ([#49](https://github.com/jpe-ansible/.github/issues/49)) ([6cabf24](https://github.com/jpe-ansible/.github/commit/6cabf240553445752931c4626970829e38ab2477))

## 0.1.0 (2026-12-12)


### Features

* **ci:** add the shared collection CI workflow ([#46](https://github.com/jpe-ansible/.github/issues/46)) ([ad5bf84](https://github.com/jpe-ansible/.github/commit/ad5bf84341bb7cadccbd66c8d904df470faed6b5))
* **workflows:** add the disclosure and main source gate workflows for organization rulesets ([9f8fe85](https://github.com/jpe-ansible/.github/commit/9f8fe8573331d985a0c0791a7cb01ce4d743157c))
* **workflows:** add the disclosure and main source gate workflows for organization rulesets ([#17](https://github.com/jpe-ansible/.github/issues/17)) ([5bd59b0](https://github.com/jpe-ansible/.github/commit/5bd59b08137824a118b2b26cbac9db59d39de070))
* **workflows:** add the OpenHands review required-workflow caller ([#31](https://github.com/jpe-ansible/.github/issues/31)) ([6fc751a](https://github.com/jpe-ansible/.github/commit/6fc751ae7c0677cb02bfeb73e14fbb9a59e38fb0))
