# Seam: the ecosystem explainer video (US-EXPLAINER-VIDEO-R010)

Provider: universal-skills US-EXPLAINER-VIDEO-R010
Consumer: .github ORG-FRONT-R017

## Wire shape

The explainer-video production skill renders the ecosystem video fully
offline: no API tokens, no paid voices, no network at render time. The
rendered artifact is one video file; the organization README links it from
the profile page, and each project's README links its own repository video.
The leak gate and the caption track are part of the render, so the linked
artifact is already past them.

## Refusal codes

A render that needs a token, a paid voice or the network refuses at the
production CLI; the README link check refuses a link that does not resolve
to a rendered artifact.

## Authoritative types

The production CLI and its offline contract: universal-skills
`US-EXPLAINER-VIDEO-R010`. The link block: `profile/README.md` and
ORG-FRONT-R017.

## Test vectors

`tests/test_readme_video.py::test_the_ecosystem_video_link_is_present_and_offline`
(planned) holds the README-side vector.
