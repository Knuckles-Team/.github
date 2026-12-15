# Seam: the use-case video hosting (PIPE-PAGES-R071)

Provider: pipelines PIPE-PAGES-R071 (the video hosting rule: release assets,
never a Pages artifact)
Consumer: .github ORG-CATALOGUE-R008

## Wire shape

The explainer-video production skill renders the ecosystem video fully
offline from the committed scene sources in `docs/video/`; no API tokens, no
paid voices, no network at render time. The rendered master (`final.mp4`),
its poster (`poster.png`), the audit contact sheet (`audit.jpg`) and the
scene content digest record (`digest.json`) publish as the four assets of the
repository's dedicated immutable `video-<version>` release. The use-case
explorer page embeds the video by release asset URL, so the Pages deploy
carries zero video bytes. A scene edit changes the scene content digest —
the SHA-256 of the canonical JSON of `script.json` and `scene.json`, hashed
in name order — recorded in `docs/video/digest.json`; the video re-renders
only when that digest changes.

## Refusal codes

VIDEO_SOURCE_MISSING — a scene source is absent or unreadable.
DIGEST_FILE_MISSING — the digest record is absent or unreadable.
SCENE_DIGEST_STALE — the recorded digest does not match the committed scene
sources; the release cut refuses until the video re-renders and the digest is
recorded again.

## Authoritative types

The hosting rule and the digest reference implementation: pipelines
`PIPE-PAGES-R071`, `reference/video-hosting.md` and `scripts/video_digest.py`
(`compute_digest`, `check`). The scene sources and their record:
`docs/video/script.json`, `docs/video/scene.json` and
`docs/video/digest.json` in this repository.

## Test vectors

`tests/test_repo_video_source.py::test_the_use_case_video_source_states_the_catalogue`
holds the source-side vector (shape, ceiling, grounding);
`::test_the_scene_content_digest_matches_the_sources` holds the digest vector
(the recorded digest equals the canonical-JSON digest of the two scene
sources).
