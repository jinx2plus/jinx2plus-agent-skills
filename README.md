# jinx2plus-agent-skills

[한국어](#korean) · [English](#english)

<a id="korean"></a>
## 프로젝트 소개

코딩 에이전트에서 재사용할 수 있는 개인 `SKILL.md` 모음입니다. 공간데이터 처리, HWP/HWPX 및 PDF 작업, 코드 그래프 탐색, Gajae Code 모델 프로필을 포함합니다.

<a id="english"></a>
## Project Overview

A personal collection of reusable `SKILL.md` files for coding agents. It covers geospatial data processing, HWP/HWPX and PDF workflows, code graph navigation, and Gajae Code model profiles.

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
| [`gajae-model-profiles`](skills/gajae-model-profiles/README.md) | Gajae Code 역할별 사용자 지정 모델 프로필 및 라우팅 설정 |

`patina` is intentionally not vendored. It is a standalone project with its own CLI, scripts, and large research artifacts; install it separately from its maintained upstream source, then keep its installation under the same host skill directory.

## Gajae Code 모델 프로필

Gajae Code의 `default`, `executor`, `planner`, `architect`, `critic` 역할에 사용할 모델과 공급자 조합을 정리했습니다.

| 프로필 | 용도 |
| --- | --- |
| `custom` | Grok 중심의 기본 프로필 |
| `normal` | xAI와 OpenAI Codex를 함께 사용하는 일반 프로필 |
| `runoppa` | OpenAI Codex 기반의 고성능 프로필 |
| `ksafer-split` | Google Antigravity, xAI, OpenAI Codex를 역할별로 분할한 프로필 |

자세한 모델 ID와 복사 가능한 `models.yml`은 [`skills/gajae-model-profiles/README.md`](skills/gajae-model-profiles/README.md)를 참고하십시오. 모델 프로필 파일에는 API 키, OAuth 토큰, `config.yml`을 포함하지 않으며, 기존 스킬 설정을 덮어쓰지 않고 별도로 추가해야 합니다.

## Install

Clone this repository on the destination computer, then install for the target agent.

```bash
git clone https://github.com/jinx2plus/jinx2plus-agent-skills.git
cd jinx2plus-agent-skills
./install.sh codex
./install.sh gajae
```

Windows PowerShell:

```powershell
git clone https://github.com/jinx2plus/jinx2plus-agent-skills.git
Set-Location jinx2plus-agent-skills
.\install.ps1 codex
.\install.ps1 gajae
```

The installer stops if a same-named skill already exists. Use `--force` only when replacing it intentionally.

For Gajae Code, skills install to `~/.gjc/agent/skills`; start a new `gjc` session afterwards. For Codex, skills install to `~/.codex/skills`; start a new Codex task afterwards.

## Updating

```bash
git pull --ff-only
./install.sh codex --force
./install.sh gajae --force
```

The repository contains only skill instructions and their needed reference files. It excludes credentials, database contents, project data, and generated artifacts. Domain skills use `KSAFER_SERVER_ROOT` as a server-root alias.

## Verified local agent environment

The following was checked on the source Windows computer on 2026-09-30. Model access and model names can change with an account, provider, or local configuration update.

| Surface | Verified version or configured default | Use here |
| --- | --- | --- |
| Codex CLI | `codex-cli 0.159.2`; `gpt-6-astra`, reasoning `low` | Main coding harness and personal-skill host |
| Gajae Code | WSL `gjc/0.18.1`; `openai-codex/gpt-5.4:medium` | Interactive coding-agent runtime |
| Gajae model profiles | `qwen3.8-max` at `medium`/`high`; `glm-5.2:high` | Alternative local Gajae profiles |
| Orca | `1.4.217` | Project, worktree, terminal, and agent-runtime orchestration UI |
| OMO | `5.0.1` (Senpi engine `2026.9.27`) | Multi-agent harness and orchestration CLI |
| Grok Agent | `agent` CLI `1.0.44` | Alternate coding-agent CLI |

### Typical workflows

Codex runs directly against the Windows workspace. Install the skills, then start a new task so the skill catalog is reloaded:

```powershell
.\install.ps1 codex
codex
```

Gajae Code runs in WSL on this computer. Install the skills to its canonical user scope, open a new WSL terminal, and start `gjc`. Invoke an installed skill as `/skill:<name>` when needed.

```bash
./install.sh gajae
gjc
# example: /skill:tamspython-geospatial
```

Use Orca when one project needs worktree isolation or a managed terminal session. Configure its agent runtime to WSL before selecting Gajae Code, because this machine's `gjc` executable is installed in WSL. OMO and the Grok Agent are separate command-line harnesses; start them from a terminal in the target repository and let each retain its own credentials and model configuration.


## New: Sports Color Design & Accessibility Skills

| Skill | When to use it |
| --- | --- |
| [`sports-palette-designer`](skills/sports-palette-designer/SKILL.md) | Design Matplotlib/Plotly charts, dashboards and reports with team-inspired colors, data-aware categorical/sequential/diverging encodings and neutral supporting UI |
| [`dataviz-accessibility-auditor`](skills/dataviz-accessibility-auditor/SKILL.md) | Audit chart contrast, approximate color-vision risks, redundant encodings, labels and semantic traffic-safety constraints |

Both skills integrate with [sports-team-colors](https://github.com/jinx2plus/sports-team-colors), whose source team HEX values remain unchanged while display colors may be derived for accessibility. They include reference checklists and manual evaluation prompts. The existing install scripts automatically copy both directories:

```bash
./install.sh codex
./install.sh gajae
```

### Required sports-team-colors revision (merged and pinned)

The new skills require `get_palette`, `audit_palette`, `matplotlib_rc`, and `plotly_layout`. Those APIs are available on `main` after [sports-team-colors PR #1](https://github.com/jinx2plus/sports-team-colors/pull/1) was merged. To make both skills reproducible, install the **tested merge commit** `e03c049`, rather than relying on an unspecified default-branch revision.

Run from a separate working directory (outside `jinx2plus-agent-skills`), in Bash or PowerShell:

```bash
git clone https://github.com/jinx2plus/sports-team-colors.git
git -C sports-team-colors checkout --detach caff63869e7f6c74f33de03c4d46d0e27907a4bc
python -m pip install -e ./sports-team-colors
python -c "from sports_colors import get_palette, audit_palette, matplotlib_rc, plotly_layout; print('sports_colors API OK')"
```

The detached HEAD is intentional: it pins the dependency to [the merged and tested revision](https://github.com/jinx2plus/sports-team-colors/commit/caff63869e7f6c74f33de03c4d46d0e27907a4bc). The new APIs are now also on `main`, but a plain `git clone` without an explicit checkout will install a moving revision. If you already cloned the library, use `git -C sports-team-colors fetch origin main` before checking out the pinned commit.

When upgrading to a new library release, update this pinned SHA to a reviewed release tag or commit after verifying that all four APIs remain compatible. The design skills are instructions, not a Python package installer. Reopen your coding-agent session after installing them.
