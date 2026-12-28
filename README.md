# GitMagotchi

GitHub 활동을 먹고 자라는 펫. GitHub Actions가 3시간마다 `pet.svg`를 갱신합니다.

## 규칙

| 활동 | XP |
|---|---|
| PR | 30 |
| 리뷰 | 20 |
| 커밋, 이슈 | 10 |
| 비공개 기여 | 5 |

- 성장: 알(0) → 베이비(100) → 키즈(500) → 청소년(2000) → 어른(6000)
- 마지막 활동 후: 0일 행복, 1~2일 보통, 3~6일 배고픔, 7~13일 아픔, 14일 이상 기절
- 행복 게이지: 최근 7일 중 활동한 날 × 20%
- XP는 `BIRTH_DATE` 이후의 활동만 셉니다.

## 햄스터

펫은 모두 햄스터이고, 주언어에 따라 털색과 머리 위 소품이 달라집니다. 주언어는 최근 1년 커밋이 가장 많은 저장소 언어이고, 커밋이 없으면 내 저장소에 가장 많은 언어를 씁니다.

| 주언어 | 햄스터 |
|---|---|
| JavaScript, TypeScript, Vue, Svelte | 리본 |
| Python, Jupyter Notebook | 새싹 |
| Kotlin | 왕관 |
| Go, HCL | 프로펠러 |
| Rust | 톱니 |
| C, C++, C#, Assembly | 안전모 |
| Swift, Dart, Objective-C | 깃털 |
| Shell, PowerShell, Makefile, Nix | 헤드폰 |
| Java, Scala, Groovy | 커피 |
| Dockerfile | 상자 |
| PHP | 고깔 |
| 그 외 | 꼬마 |

직접 고르려면 워크플로의 `PET_LANGUAGE`에 언어 이름(예: `Go`)을 적습니다. `read:user` 토큰으로는 비공개 저장소의 언어가 반영되지 않습니다.

## 내 프로필에 붙이기

터미널 없이 GitHub 웹에서 할 수 있습니다.

1. [**이 템플릿으로 저장소 만들기**](https://github.com/knockinthecave/gitmagotchi/generate)를 누릅니다. 이름은 `gitmagotchi`, 공개 범위는 **Public**으로 합니다. Fork는 예약 워크플로가 꺼진 채로 만들어지니 템플릿을 쓰세요.
2. [토큰을 발급](https://github.com/settings/tokens/new)합니다. classic 토큰에 `read:user` 권한만 주고 만료일을 설정하세요.
3. 만든 저장소의 Settings → Secrets and variables → Actions → **New repository secret**에서 이름 `GITMAGOTCHI_PAT`로 토큰을 등록합니다.
4. `.github/workflows/pet.yml`의 `BIRTH_DATE`를 펫이 태어날 날짜(예: 오늘)로 바꾸고, `PET_LANGUAGE`는 `""`로 비우거나(자동 판정) 원하는 언어를 적어 커밋합니다.
5. Actions 탭 → **Feed GitMagotchi** → **Run workflow**를 누릅니다. 끝나면 저장소에 `pet.svg`가 생깁니다.
6. 프로필 저장소(`<아이디>/<아이디>`, 없으면 Public으로 만들기)의 README에 아래 코드를 넣습니다. `<아이디>`는 본인 GitHub 아이디로 바꿉니다.

```markdown
![GitMagotchi](https://raw.githubusercontent.com/<아이디>/gitmagotchi/main/pet.svg)
```

## 주의

- 토큰은 코드나 채팅에 붙여넣지 말고 Actions secret에만 넣으세요.
- 비공개 기여도 반영하려면 GitHub 프로필 설정의 "Private contributions" 표시를 켜세요.
- 공개 저장소는 60일간 활동이 없으면 예약 워크플로가 꺼질 수 있습니다. Actions 탭에서 다시 켜면 됩니다.
- 이미지 캐시 때문에 프로필 반영이 몇 분 늦을 수 있습니다.

## 코드 구조

| 파일 (`gitmagotchi/`) | 역할 |
|---|---|
| `__main__.py` | 실행 진입점, 환경 변수 읽기 |
| `github.py` | GitHub API 호출 |
| `pet.py` | XP, 성장, 기분 규칙 |
| `species.py` | 햄스터 도트 그림, 언어별 색과 소품 |
| `sprite.py` | 펫 그리기 |
| `card.py` | 카드 그리기 |
| `demo.py` | 토큰 없이 보는 샘플 |

## 로컬에서 보기

```bash
python3 -m gitmagotchi --demo
```

```bash
python3 -m unittest discover -s tests
```
