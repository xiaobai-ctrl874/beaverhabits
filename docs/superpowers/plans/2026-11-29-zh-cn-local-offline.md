# Simplified Chinese and local offline implementation plan

> For agentic workers: execute inline with superpowers:executing-plans. User approved the design and implementation on 2026-11-29.

**Goal:** Run the existing habit tracker in Simplified Chinese on Windows without external internet during normal use.

**Architecture:** Keep NiceGUI, FastAPI, and the existing disk-backed habits. Add a small explicit translation module and an offline configuration profile. Use a separate preparation step and a download-free launcher, with task-created environments, caches, temporary files, and data on E:.

**Tech stack:** Python >=3.12, NiceGUI, FastAPI, pytest, PowerShell.

**Spec:** `docs/superpowers/specs/2026-11-29-zh-cn-local-offline-design.md`.

## Global constraints

- Work in the user's fork on `feat/zh-cn-local-offline`.
- Keep the original storage schema and English configuration option.
- Daily startup must not download dependencies or require external internet.
- New environments, caches, temporary files, and data must stay on E:.
- Default local listener is `127.0.0.1:8081`.

## Review focus

- Existing custom completion-status values remain stored unchanged.
- Offline mode overrides accidentally configured online integrations and external database URLs.
- Chinese dates and labels render without changing locale globally.
- Restart preserves habits and notes; application state stays in the project.
- Launch from a different working directory still resolves assets and data correctly.

## Task 1: Local runtime and offline profile

Files: `beaverhabits/configs.py`, `beaverhabits/local.py`, `beaverhabits/frontend/layout.py`, `beaverhabits/routes/routes.py`, `scripts/prepare-local.ps1`, `scripts/start-local.ps1`, Windows `.cmd` wrappers, `tests/test_local_offline.py`.

- [x] Add failing tests for offline integration suppression, local database/storage defaults, and launcher path behavior.
- [x] Prepare the dependency environment on E: and run the relevant baseline tests.
- [x] Add offline settings and a loopback-only local entry point; disable external runtime integrations and serve assets locally.
- [x] Add preparation/launch scripts with explicit E: runtime, cache, and temporary directories.
- [x] Run the new tests and commit.

## Task 2: Simplified Chinese

Files: `beaverhabits/i18n.py`, everyday frontend modules, date helpers, `tests/test_i18n.py`.

- [x] Add failing tests for translation, fallback, Chinese weekdays/months, and unchanged persisted status keys.
- [x] Implement `t(message: str, **values) -> str` and date helpers with `LANGUAGE=zh-CN` / `en` configuration.
- [x] Replace everyday user-facing strings explicitly; set NiceGUI language so built-in calendar/upload labels are localized.
- [x] Run translation and existing affected tests and commit.

## Task 3: End-to-end verification and handoff

Files: `README.zh-CN.md`, `README.md`, runtime/network and persistence tests.

- [x] Start the local server and inspect real rendered UI; create a Chinese habit, mark completion, and verify notes/statistics.
- [x] Verify local requests with external network denied and check all required scripts/styles/fonts/icons are same-origin.
- [x] Restart and verify habit data persists; keep test data separate from the user's empty data folder.
- [x] Review the branch, resolve substantive findings, run final relevant tests, and push to the fork.
- [x] Provide the local URL, start script, repository branch, and verified limitations.


Execution notes: completed inline in the dedicated E: clone. User asked to finish the working version without additional features or an extensive review. Full tests and browser checks passed; external-network-denied restart/persistence verification passed. Data saves were strengthened with fsync, atomic replacement, last-good backup recovery, and graceful-shutdown flush. Tests and runtime data are kept outside version control. Push and final app startup are the remaining handoff steps.
