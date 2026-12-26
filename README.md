# jinx2plus-agent-skills

[한국어](#korean) · [English](#english)

<a id="korean"></a>
## 프로젝트 소개

코딩 에이전트에서 재사용할 수 있는 개인 `SKILL.md` 모음입니다. 주로 T3 Code에서 사용하며, 여러 공급자 모델의 병렬 위임, 공간데이터 처리, HWP/HWPX 및 PDF 작업, 코드 그래프 탐색을 포함합니다.

<a id="english"></a>
## Project Overview

A personal collection of reusable `SKILL.md` files for coding agents. They are used mainly in T3 Code and cover multi-provider delegation, geospatial data processing, HWP/HWPX and PDF workflows, and code graph navigation.

---

Portable personal `SKILL.md` collection for Codex, Chatgpt, Gemini, Github Copilot on T3code.

## Included skills

| Skill | Purpose |
| --- | --- |
| `tamspython-geospatial` | TAMSPython, PostGIS, DTG, EPSG:32652, and topology-safe processing |
| `ksafer-hwpx-manual` | KSAFER HWPX manual edits with structure and layout validation |
| `kordoc` | Korean HWP/HWPX document workflows |
| `rhwp-cli` | HWP/HWPX inspection and rendering through rhwp |
| `pdf` | PDF creation, inspection, and visual QA |
| `graphify` | Codebase graph analysis and repository navigation |
| `ksafer-manual` | KSAFER 운영매뉴얼 MD·HWPX 검토, 수정, 서식 보존 검증을 한 번에 처리 |
| `ksafer_heatmap` | 국도 위험구간 Excel을 라인 GeoPackage와 청별 순위 지도 JPG로 변환 |
| `tta-hwpx-format` | TTA 성능평가 HWPX 매뉴얼 서식 개선과 실행 명령 표 구성 |
| `fact-check-verify` | 문서의 경로, 포트, 버전, 해시 같은 사실을 원천과 대조하는 읽기 전용 검증 |
| `ai-handoff-protocol` | 긴 작업을 다른 AI 세션이나 사람에게 넘기고 이어받는 HANDOFF 기록 |
| `t3-orchestration` | T3 Code에서 여러 공급자 모델을 병렬로 위임하고 교차 검토 |
| `token-budget` | 큰 로그, 검색 결과, 긴 인수인계에서 모델 입력을 줄이는 방법 |
| `caveman` | 사실은 그대로 두고 답변을 짧게 쓰는 응답 방식. `t3-orchestration`과 `token-budget`이 기본으로 사용 |
| `ponytail` | 필요한 만큼만 고치는 최소 변경 코딩 모드 (`lite`, `full`, `ultra`) |
| `ponytail-review` | 변경분의 버그, 보안, 부하, 테스트, 군더더기 검토 |
| `ponytail-audit` | 저장소 전체를 같은 기준으로 점검 |
| `ponytail-debt` | `shortcut:` 주석으로 미뤄 둔 작업 목록 정리 |
| `ponytail-gain` | ponytail 벤치마크의 절감 수치 표시 |
| `ponytail-help` | ponytail 단계와 명령 안내 |
| `humanize-korean` | 의미와 사실을 보존하는 한국어 교정·교열·윤문 (작업표 스크립트 포함) |
| `humanize-scan` | 한국어 글의 AI 문체 신호를 실측 상위 6개 항목으로 빠르게 점검 |

`patina` is intentionally not vendored. It is a standalone project with its own CLI, scripts, and large research artifacts; install it separately from its maintained upstream source, then keep its installation under the same host skill directory.

Some skills refer to other skills that are not vendored here. Install them from their own sources if you need those steps: `prism` (logic review in `ksafer-manual`) and `omo:remove-ai-slops`. If one is not installed, the agent should skip that step and say so.

`humanize-korean` includes rules adapted from [im-ai-copyeditor](https://github.com/Turtle-Hwan/im-ai-copyeditor) (MIT). `caveman` is an unmodified copy of the `SKILL.md` from [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (Apache-2.0); its `ultracave` and `megacave` sibling skills are not included. The six `ponytail` skills are unmodified copies from [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) (MIT); its Claude Code band and automatic activation need the upstream plugin. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Install

Clone this repository on the destination computer, then install the skills into the Codex skill folder.

```bash
git clone https://github.com/jinx2plus/jinx2plus-agent-skills.git
cd jinx2plus-agent-skills
./install.sh codex
```

Windows PowerShell:

```powershell
git clone https://github.com/jinx2plus/jinx2plus-agent-skills.git
Set-Location jinx2plus-agent-skills
.\install.ps1 codex
```

Skills install to `~/.codex/skills`. The installer stops if a same-named skill already exists. Use `--force` only when replacing it intentionally. Start a new agent task afterwards so the skill catalog is reloaded.

## Updating

```bash
git pull --ff-only
./install.sh codex --force
```

The repository contains only skill instructions and their needed reference files. It excludes credentials, database contents, project data, and generated artifacts. Domain skills use `KSAFER_SERVER_ROOT` as a server-root alias.

## Orchestration

T3 Code is the main orchestration tool. It runs Codex, Claude Code, Gemini and other connected providers from one place, and the `t3-orchestration` skill describes how to split work across them. Checked on the source Windows computer on 2026-12-11: `codex-cli 0.177.0`, Claude Code `2.1.345`, Gemini CLI `0.47.0`.

## Sports Color Design & Accessibility Skills

| Skill | When to use it |
| --- | --- |
| [`sports-palette-designer`](skills/sports-palette-designer/SKILL.md) | Design Matplotlib/Plotly charts, dashboards and reports with team-inspired colors, data-aware categorical/sequential/diverging encodings and neutral supporting UI |
| [`dataviz-accessibility-auditor`](skills/dataviz-accessibility-auditor/SKILL.md) | Audit chart contrast, approximate color-vision risks, redundant encodings, labels and semantic traffic-safety constraints |

Both skills integrate with [sports-team-colors](https://github.com/jinx2plus/sports-team-colors), whose source team HEX values remain unchanged while display colors may be derived for accessibility. They include reference checklists and manual evaluation prompts. The install scripts copy both directories with the other skills.

### Required sports-team-colors revision (merged and pinned)

The new skills require `get_palette`, `audit_palette`, `matplotlib_rc`, and `plotly_layout`. Those APIs are available on `main` after [sports-team-colors PR #1](https://github.com/jinx2plus/sports-team-colors/pull/1) was merged, and PR #2 fixed the diverging and categorical palettes. To make both skills reproducible, install the **tested merge commit** `caff638` ([sports-team-colors PR #2](https://github.com/jinx2plus/sports-team-colors/pull/2)), rather than relying on an unspecified default-branch revision.

Run from a separate working directory (outside `jinx2plus-agent-skills`), in Bash or PowerShell:

```bash
git clone https://github.com/jinx2plus/sports-team-colors.git
git -C sports-team-colors checkout --detach caff63869e7f6c74f33de03c4d46d0e27907a4bc
python -m pip install -e ./sports-team-colors
python -c "from sports_colors import get_palette, audit_palette, matplotlib_rc, plotly_layout; print('sports_colors API OK')"
```

The detached HEAD is intentional: it pins the dependency to [the merged and tested revision](https://github.com/jinx2plus/sports-team-colors/commit/caff63869e7f6c74f33de03c4d46d0e27907a4bc). The new APIs are now also on `main`, but a plain `git clone` without an explicit checkout will install a moving revision. If you already cloned the library, use `git -C sports-team-colors fetch origin main` before checking out the pinned commit.

When upgrading to a new library release, update this pinned SHA to a reviewed release tag or commit after verifying that all four APIs remain compatible. The design skills are instructions, not a Python package installer. Reopen your coding-agent session after installing them.
