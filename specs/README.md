# Organization-owned specifications

The organization repository owns cross-repository governance contracts and its own
public front door. Runtime, engine, connector, UI, and workspace implementation specs
remain in their owner repositories. See the [public specification status](https://knuckles-team.github.io/status/).

Every spec here provides `spec.md`, `plan.md`, `tasks.md`, `test-spec.md`, `requirements.md`
(the definition of every requirement ID the spec owns, one row per ID).
Delivery state is computed at read time from the default-branch head and is never committed. A cross-repository governance spec can set
rules and track owner-native receipts; it cannot declare a component accepted on its own.

## Specifications

- [`crossrepo-authority-governance`](crossrepo-authority-governance/spec.md) — ORG-AUTH:
  ORG-AUTH-R001–ORG-AUTH-R005, the duplicate-authority register.
- [`organization-front-door`](organization-front-door/spec.md) — ORG-FRONT:
  ORG-FRONT-R001 to R002, R006 to R007, R012, R014 to R017, R019, R020: the organization README, its checks and the redirects from the old site addresses. The site itself moved to the `knuckles-team.github.io` repository as `SITE-FRONT`.
- [`usecase-catalogue`](usecase-catalogue/spec.md) — ORG-CATALOGUE:
  ORG-CATALOGUE-R001–ORG-CATALOGUE-R005, the cross-domain use-case catalogue
  (universe, join states, question bands, coverage, proposed gap rows).
