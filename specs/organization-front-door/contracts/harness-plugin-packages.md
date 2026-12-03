# Contract: harness plugin packages on the front door

Provider: arbora ARBORA-HARNESS-PLUGINS-R018.1
Consumer: .github ORG-FRONT-R012

The organization front door names each published harness plugin package and its install command. Arbora owns the names.

## Wire shape

One README line per harness, in the section `Use Arbora from your coding harness`:

```markdown
- **<harness>**: [`@knuckles-team/arbora-plugin-<harness>`](https://www.npmjs.com/package/@knuckles-team/arbora-plugin-<harness>) — `<install command>`
```

## Refusal codes

- None at runtime. A line whose package name differs from the arbora rows fails `tests/test_front_door.py`.

## Authoritative types

- Provider: arbora `arbora/harness_plugins/cli.py::package_command`.
- Consumer: `profile/README.md`.

## Test vectors

- Consumer: `tests/test_front_door.py::test_front_door_lists_each_harness_plugin` (planned).
