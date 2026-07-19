# Contributing

Contributions are welcome when they make the Skill clearer, safer, easier to install, or more reliable for original Chinese songwriting.

## Before opening a pull request

1. Keep private course files, screenshots, chat exports, real account data, copyrighted lyrics, and unpublished user material out of the repository.
2. Do not add real singer imitation prompts or lightly rewritten existing lyrics.
3. Add or update a representative case in `skills/suno-fanqie-music/test-prompts.json` when behavior changes.
4. Run `python scripts/validate_repo.py`.
5. Explain why the change helps, not only what files changed.

## Documentation style

- Prefer plain Chinese and directly reusable examples.
- Mark time-sensitive product facts with a verification date and official source.
- Treat Hook length, line length, platform audience, and genre guidance as heuristics rather than guarantees.
- Keep the core `SKILL.md` focused; move detailed material into `references/`.
