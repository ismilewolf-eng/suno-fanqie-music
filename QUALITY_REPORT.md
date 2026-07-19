# Quality report

> Review date: 2026-07-19
>
> Candidate: `v0.1.0`
>
> Independent score: **89/100 — suitable for a public first release**

This score follows the Luban nine-dimension rubric. It is deliberately conservative: local structure, saved examples, and the public Codex install path are verified, while target-host imports, generated audio, and listening tests have not happened yet.

## Verification snapshot

- Repository validator: **17 PASS / 0 WARN / 0 FAIL**.
- Luban release check: **14 PASS / 0 WARN / 0 FAIL**.
- Public/private boundary scan: no private source documents, screenshots, obvious secrets, personal home paths, or unfinished placeholders.
- Markdown links: all local relative links resolve.
- WorkBuddy package: nine expected files; current deterministic rebuild SHA-256 `c2fe1f7eaedfb05af3ae9ca2d5ab44141626730a1526a7fc8afb0124fe57baee`.
- Showcase: 1200 × 675, four frames, 11.1 seconds, built directly from the saved bitter-love and grassland examples.
- Public installation: `npx skills add ismilewolf-eng/suno-fanqie-music --agent codex --skill suno-fanqie-music -y --copy` completed in a clean temporary repository; all nine installed files matched the release source byte-for-byte.

## Nine-dimension score

| Dimension | Score | Evidence and remaining gap |
|---|---:|---|
| Frontmatter and triggers | 7/7 | Supported two-field frontmatter, Chinese/English triggers, and explicit negative boundaries. |
| Workflow clarity | 12/12 | Seven request routes, fixed three-column contract, eight-step creation flow, and separate diagnosis/template/A-B/current-rule branches. |
| Failure-mode encoding | 11/12 | Eight failure classes include a first response and fallback. Missing: a fully inlined fallback when a host cannot load `references/`. |
| Checkpoint design | 6/6 | Output conflict, current rules, audio claims, and external publishing each have an explicit checkpoint. |
| Executable specificity | 16/17 | Copy-ready templates, Style formula, ten-point gate, local-edit order, and production package are concrete. “Memorable” and “singable” still require listening judgment. |
| Resource integration | 4/4 | Five routed references, nine regression prompts, three examples, a reproducible showcase, and host metadata are linked coherently. |
| Overall architecture | 11/12 | The 184-line core delegates detail to references and separates public material from private sources. Cross-runtime CI and a real install matrix are still absent. |
| Measured behavior | 15/23 | Two local checkers, three mode examples, deterministic ZIP, reproducible GIF, and public Codex install pass. Target-host imports, actual prompt-run records, Suno audio, and listening tests remain open; the score is unchanged pending an independent rescore. |
| Counterexamples and blacklist | 7/7 | Covers abstract filler, generic prop packs, forced-rhyme wording, mixed-variable tests, loudness bias, stale rules, and analysis leaking into default output. |
| **Total** | **89/100** | **Mature public `v0.1.0` candidate; not yet an all-platform-verified release.** |

The public examples were later refreshed into distinct bitter-love and grassland routes, with matching trigger, Style, showcase, and regression-prompt coverage. The score remains 89 rather than being raised without a complete re-run on public hosts.

## Publication status

- [x] Create a clean standalone Git repository and inspect the final staged file list.
- [x] Push the public repository to `ismilewolf-eng/suno-fanqie-music`.
- [x] Run the documented install from a clean directory and compare all installed files.
- [x] Fetch the public `README.md` from GitHub `main` and verify UTF-8 content and relative paths.
- [ ] Visually verify all badges, GIF animation, anchors, and mobile wrapping on GitHub.
- [ ] Complete account-level imports for Claude, WorkBuddy, and CodeBuddy.

There are no remaining content-layer or public Codex-install P0 defects. Cross-host imports and visual storefront checks remain validation work, not blockers to the first public release.

### P1 — first validation release

- Save actual results for the nine regression prompts, including host, model, Skill version or commit, output, and PASS/FAIL.
- Import the ZIP into a real WorkBuddy account and record the result.
- Keep “official structure supported” separate from “installed successfully on this account.”
- Add one real Suno generation and a human listening sheet when platform access is available.

### P2 — hardening

- Run repository validation automatically on Windows and Linux.
- Export a clearly labeled single-file prompt and knowledge bundle for manual migration to Doubao-like hosts.

## Compatibility interpretation

- **Codex:** native Skill structure; verified locally and through a clean public `npx` install.
- **WorkBuddy / CodeBuddy:** official native Skill or plugin structures are supported; this repository includes the required package/metadata, but account-level installation is still unverified.
- **Doubao App:** no official evidence was found for installing an arbitrary GitHub `SKILL.md`; use manual prompt/knowledge migration, not the word “installation.”
- **Other agents:** native use requires explicit support for discovering `SKILL.md`, importing a Skill ZIP/directory, or declaring a `skills` path in a plugin manifest.

See [COMPATIBILITY.md](COMPATIBILITY.md) for current evidence and installation paths.
