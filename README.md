# Hugo Agent Builder v2

Claude Code와 Codex용 커스텀 에이전트를 설계·검토하고, portable Agent Skill을 품질 검토하는 도구 모음입니다.

Hugo Agent Builder v2는 작업 난이도에 따라 Lite, Standard, Strict 절차를 선택하고, 권한 경계·출력 형식·완료 증거·비용을 함께 점검합니다. OpenAI용 플러그인에는 native `skill-creator`가 초안을 만들고 Hugo가 품질 게이트를 담당하는 `hugo-agent-workflow`도 포함됩니다.

## 포함된 구성

- `hugo-agent-builder-v2/`: Claude Code와 Codex에서 사용할 수 있는 독립형 portable Skill
- `plugins/hugo-agent-pipeline/`: Codex·ChatGPT 데스크톱 앱용 플러그인
- `.agents/plugins/marketplace.json`: GitHub 저장소를 Codex marketplace로 등록하기 위한 카탈로그
- `evals/`: 12개 비교 과제, 평가 기준, 결과

## 빠른 설치: Codex 플러그인

Codex CLI에서 이 GitHub 저장소를 marketplace로 등록하고 플러그인을 설치합니다.

```bash
codex plugin marketplace add hugo6901/hugo-agent-builder-v2
codex plugin add hugo-agent-pipeline@hugo-agent-builder-v2
```

설치 상태를 확인하려면 다음 명령을 사용합니다.

```bash
codex plugin marketplace list
codex plugin list
```

그다음 ChatGPT 데스크톱 앱을 다시 시작하고 새 채팅을 여십시오. Work 모드 또는 Codex의 Plugins Directory에서 `Hugo Agent Pipeline`을 선택하거나 활성화할 수 있습니다. 조직 정책이 외부 marketplace 설치를 제한하면 관리자 승인이 필요할 수 있습니다.

업데이트가 배포된 뒤에는 marketplace와 플러그인을 갱신합니다.

```bash
codex plugin marketplace upgrade hugo-agent-builder-v2
codex plugin add hugo-agent-pipeline@hugo-agent-builder-v2
```

## 독립형 Skill 설치

전체 플러그인 대신 Hugo Agent Builder v2만 사용하려면 저장소를 복제한 뒤 Skill 폴더를 사용자 전역 Skill 경로에 복사합니다.

### Windows PowerShell

```powershell
git clone https://github.com/hugo6901/hugo-agent-builder-v2.git
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force ".\hugo-agent-builder-v2\hugo-agent-builder-v2" "$HOME\.agents\skills\hugo-agent-builder-v2"
```

### macOS 또는 Linux

```bash
git clone https://github.com/hugo6901/hugo-agent-builder-v2.git
mkdir -p ~/.agents/skills
cp -R ./hugo-agent-builder-v2/hugo-agent-builder-v2 ~/.agents/skills/hugo-agent-builder-v2
```

설치 후 앱이나 Codex 세션을 다시 시작하고 새 채팅에서 사용하십시오.

## 사용 방법

스킬은 요청의 의미가 설명과 일치하면 자연 호출될 수 있습니다. 중요한 작업이나 재현 가능한 테스트에서는 이름을 명시하는 편이 확실합니다.

### 자연 호출 예시

- “읽기 전용으로 저장소 장애 원인을 조사하는 Codex 에이전트를 만들어줘.”
- “이 Claude Code 서브에이전트의 권한과 완료 조건을 검토해줘.”
- “이 portable Skill이 배포 가능한 품질인지 검사해줘.”

### 명시적 호출 예시

- “`hugo-agent-builder-v2`를 사용해서 Codex 에이전트를 만들어줘.”
- “`hugo-agent-workflow`로 portable Skill을 만들고 품질 게이트까지 실행해줘.”

표면에 따라 `$hugo-agent-builder-v2` 또는 설치된 스킬 선택 UI처럼 명시 호출 문법이 제공될 수 있습니다. `/명령어`는 필수 조건이 아닙니다.

## 권장 워크플로

### 에이전트 생성 또는 검토

1. Hugo가 Claude Code 또는 Codex 대상 형식을 선택합니다.
2. 위험도에 따라 Lite, Standard, Strict 절차를 적용합니다.
3. 최소 권한과 검증 가능한 완료 조건을 포함한 산출물을 만듭니다.
4. 포함된 validator로 구조와 필수 필드를 검사합니다.

### Portable Skill 생성

플러그인을 설치한 경우 권장 파이프라인은 다음과 같습니다.

1. native `skill-creator`가 초안을 담당합니다.
2. `hugo-agent-workflow`가 Hugo Agent Builder v2의 검토 기준을 적용합니다.
3. 기계 검증과 최대 2회의 제한된 수정 루프를 실행합니다.
4. 통과 여부와 남은 위험을 보고합니다.

native `skill-creator`를 사용할 수 없는 환경에서는 Hugo Agent Builder v2가 portable Skill 초안도 만들 수 있습니다. 단순하고 저위험인 작업은 독립형 Skill만으로 충분하며, 반복 배포나 팀 표준화에는 플러그인 파이프라인이 적합합니다.

## 팀 배포

팀원은 각자 위의 marketplace 등록 및 플러그인 설치 명령을 한 번 실행하면 됩니다. 조직에서 설치 소스를 중앙 관리하려면 관리자가 이 저장소를 허용된 marketplace로 등록하고 설치 정책을 배포해야 합니다.

두 스킬의 상호 보완 워크플로는 `plugins/hugo-agent-pipeline/skills/hugo-agent-workflow/`에 포함되어 있으므로 Hugo Skill만 따로 전달하는 것과 달리 플러그인을 공유하면 파이프라인 규칙도 함께 배포됩니다. native `skill-creator` 자체는 OpenAI 환경이 제공하는 시스템 스킬을 사용하며 이 저장소에 복제하지 않습니다.

## 검증 결과

12개 순차 비교 과제에서 Hugo Agent Builder v2는 다음 결과를 기록했습니다.

- 12/12 과제 승리
- 평균 블라인드 점수 28.67/30
- 12/12 과제 5분 내 완료
- 12/12 후보 산출물 또는 리뷰가 플랫폼 유효성 검사 통과
- 별도 20개 트리거 세트에서 precision 100%, recall 100%

상세 결과와 제한 사항은 [`evals/results.md`](evals/results.md)에서 확인할 수 있습니다.

## 저장소 구조

```text
.
|-- .agents/plugins/marketplace.json
|-- evals/
|-- hugo-agent-builder-v2/
`-- plugins/hugo-agent-pipeline/
```

## 라이선스

현재 별도 오픈소스 라이선스가 지정되지 않았습니다. 따라서 소스 열람은 가능하지만 재사용·수정·재배포 권한은 자동으로 부여되지 않습니다. 공개 배포 전에 원하는 라이선스(MIT, Apache-2.0 등)를 선택해 `LICENSE` 파일과 플러그인 manifest에 추가하는 것을 권장합니다.
