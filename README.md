# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/janiyabautista613/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/janiyabautista613/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass. Entry for the
[One-Shot TypeScript Prompt Formula](https://make.fun/competitions/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
bounty on make.fun.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## The formula

`main.py` prints a single paste-ready prompt that:

- sets the agent's role (senior TypeScript engineer, one pass),
- takes `[APP]` and `[ACCEPTANCE]` placeholders so it adapts to any project,
- forbids every type escape hatch (`any`, `as any`, `@ts-ignore`,
  `@ts-expect-error`, `eslint-disable`) and requires boundary validation,
- demands explicit error handling, tests shipped with the code, and a
  non-negotiable build + lint + test gate,
- makes the agent prove its work (paste gate outputs, list changed files)
  before calling the app shipped.

## License

MIT — see [LICENSE](LICENSE).
