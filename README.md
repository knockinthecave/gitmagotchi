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

## 동물

최근 1년 커밋이 가장 많은 저장소 언어로 정해집니다. 커밋이 없으면 내 저장소에 가장 많은 언어를 씁니다.

| 주언어 | 동물 |
|---|---|
| JavaScript, TypeScript, Vue, Svelte | 고양이 |
| Python, Jupyter Notebook | 뱀 |
| Java, Scala, Groovy | 커피잔 |
| Kotlin | 곰 |
| Go, HCL | 고퍼 |
| Rust | 게 |
| C, C++, C#, Assembly | 거북이 |
| Swift, Dart, Objective-C | 새 |
| Shell, PowerShell, Makefile, Nix | 펭귄 |
| Dockerfile | 고래 |
| PHP | 코끼리 |
| 그 외 | 슬라임 |

직접 고르려면 워크플로의 `PET_LANGUAGE`에 언어 이름(예: `Go`)을 적습니다. `read:user` 토큰으로는 비공개 저장소의 언어가 반영되지 않습니다.

## 설치

1. 이 폴더를 **공개** 저장소로 올립니다.
2. [토큰을 발급](https://github.com/settings/tokens)합니다. classic 토큰에 `read:user` 권한만 주고 만료일을 설정하세요.
3. 저장소 Settings → Secrets and variables → Actions에 `GITMAGOTCHI_PAT` 이름으로 등록합니다.
4. `.github/workflows/pet.yml`의 `BIRTH_DATE`를 원하는 날짜로 바꿉니다.
5. Actions 탭에서 **Feed GitMagotchi**를 한 번 실행합니다.
6. 프로필 README(`<아이디>/<아이디>` 저장소)에 추가합니다.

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
| `species.py` | 언어별 동물, 도트 그림, 색 |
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
