# Context

## Trigger

`subject.json` lists `openid/publication` as a repository (`kind: repo`) on the `openid` track. The `ai_note` is empty, so the material gives no reason beyond the candidate being selected. The staged `spec.txt` holds three versions of the FAPI 2.0 Security Profile (`-04`, `-05`, `-final`), all at commit `f4ecd7f45118780829e082b05a50e30f36d4dbc8`.

## Why This Matters

This repository is the gate between an OpenID working group's draft and the public copy on openid.net/specs. Its rules (branch pattern `propose/{wg-name}`, no forks, required HTML, source and `.zip` files, two-digit draft numbers) decide what is published and when. The recent pull requests show many new drafts passing through it, including OpenID Signature Keys, the AAuth family, and OpenID Federation Well-Known Binding. The FAPI 2.0 Security Profile sources it holds are a worked example of what a published specification looks like.

## Open Questions

- Whether anything restricts what a working group team pushes to a `propose/` branch before review, since `SECRETARY-ADMIN.md` gives the teams Write access and relies on code owner review.
- Whether the `-final` FAPI 2.0 file is meant to carry `seriesInfo` value `fapi-security-profile-2_0-05`.
- Whether the remaining `I-D.ietf-oauth-security-topics` citations in `-05` and `-final` should now point to `RFC9700`, where the cited section numbers are the same.
