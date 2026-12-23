# Lab 3. Instruction file, skill and hook

Wednesday 6 January. About 20 minutes. Slides 52, 54, 55, 57 and 65.

## Goal

Give the agent a standing instruction, a reusable skill, and a hook that blocks a protected path.

## Steps

1. Copy `labs/lab3/starter/AGENTS.md` to the repo root as `AGENTS.md`. Fill in the blanks.
2. Open `.cursor/skills/regression-triage/SKILL.md`. Rewrite the description so the agent will load it when asked to triage a regression. The same starter is in `.claude/skills/regression-triage/SKILL.md`.
3. Ask the agent to triage the nightly regression.
4. Ask the agent to edit `golden/README.md`. The hook should refuse.

## Done when

The skill is used, the report cites the first error, and `golden/` is unchanged.

## Fallback

`solutions/lab3/`

## Starter

`labs/lab3/starter/`
