# Release checklist

## Before the first public push

- [x] Public export is separated from the private maintenance repository.
- [x] No PDF, PPTX, course screenshot, private chat export, `PROJECT_CONTEXT.md`, or `llm-wiki/` is included.
- [x] MIT license and third-party notice are present.
- [x] README contains a one-line install command and a first prompt.
- [x] Three saved examples and a reproducible showcase are present.
- [x] Local repository validation passes.
- [x] WorkBuddy local ZIP builder and CodeBuddy GitHub marketplace metadata are present.
- [x] Review the final staged file list before committing.
- [x] Create the GitHub repository as `ismilewolf-eng/suno-fanqie-music`.
- [x] Push the reviewed initial commit.

## After the repository is public

- [x] Run `npx skills add ismilewolf-eng/suno-fanqie-music` from a clean temporary directory.
- [x] Confirm the installed Skill contains `SKILL.md`, `agents/`, and all five references; all nine files match the source byte-for-byte.
- [ ] Open the GitHub README and verify badges, GIF, anchors, relative links, Chinese text, and mobile wrapping.
- [ ] Confirm the skills.sh badge and listing resolve.
- [ ] Verify Claude marketplace metadata or document any unsupported field.
- [ ] Upload `dist/suno-fanqie-music-workbuddy.zip` to WorkBuddy and run one creation prompt.
- [ ] Add the CodeBuddy marketplace from GitHub and verify plugin installation.
- [x] Create release `v0.1.0` with notes explaining why the public/private split exists and attach the WorkBuddy ZIP.

## Two-week回炉

- [ ] Review GitHub views, clones, issues, and installation feedback.
- [ ] Check whether visitors understand the difference between default three-column output and the full production pack.
- [ ] Add regression prompts only for real failures; do not grow the Skill from imagined edge cases.
- [ ] Re-check Suno official guidance before changing static Style advice.
