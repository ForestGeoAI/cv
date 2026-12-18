# CV — Sanghyuk Lee

이상혁(Sanghyuk Lee)의 CV 페이지입니다. 주소: https://forestory.kr/ (Settings → Pages의 Custom domain으로 연결)

## 구성
| 파일 | 내용 |
|---|---|
| `cv.html` | CV 페이지 본문. 사진과 스타일이 모두 이 파일 하나에 들어 있습니다 |
| `cv_ko.pdf` | 한글 이력서. "한글 이력서 (PDF)" 버튼이 내려주는 파일로, 한글 원본(HWPX)을 PDF로 바꾼 것입니다 |
| `papers/` | 논문 원문 PDF. 논문 DOI 옆의 "PDF" 버튼이 내려주는 파일로, 파일 이름은 CV 생성 스크립트(`build_cv.py`의 `PAPER_FILES`)에 적힌 이름과 같아야 합니다 |
| `lectures/` | 초청강연·특강 발표자료 PDF. 강연 기관 줄 옆의 "PDF" 버튼이 내려주는 파일로, 강연 일자와 파일 이름의 짝은 `build_cv.py`의 `TALK_FILES`에 적혀 있습니다 |
| `lectures/cnu-ai-agent-2026/` | 충남대 AI 에이전트 특강(2026.11.10.·11.17.) 강의 사이트. ForestGeoAI/LECTURE 저장소를 복사한 것으로, 원본을 가리키던 링크는 이 폴더 안을 가리키게 바꿨습니다. "Site" 버튼이 새 탭으로 엽니다(`build_cv.py`의 `TALK_SITES`) |
| `presentations/` | 학회발표 포스터·발표자료·초록 PDF 29건. 해외 학회 발표와, 2022년 이후 국내 발표 중 이상혁 제1저자인 것에만 "PDF" 버튼이 보이고 나머지는 올려만 둡니다. 시트 행(일자·제목)과 파일 이름의 짝은 `build_cv.py`의 `PRES_FILES`에 있습니다. 20MB가 넘던 스캔 포스터 5건은 웹용으로 줄인 사본입니다 |
| (ECVAM 저장소) | forestory.kr/ecvam/ 의 국토환경성평가지도 활용안내 사이트는 이 저장소에 두지 않고, 배포할 때마다 ForestGeoAI/ECVAM 저장소의 최신본을 가져와 `_site/ecvam/`에 넣습니다(`deploy.yml`). ECVAM만 고친 뒤 바로 반영하려면 Actions → Deploy CV → Run workflow |
| `make_pdf.py` | `cv.html`을 인쇄용 스타일로(접힌 목록은 모두 펼쳐서) PDF로 만드는 스크립트 |
| `.github/workflows/deploy.yml` | `main`에 push 할 때마다 실행되는 배포 작업 |

## 갱신 방법
`cv.html`만 새 파일로 바꿔서 push 하면 됩니다. 배포 작업이 `cv.html`을 사이트 첫 화면으로 올리고, 같은 내용을 인쇄한 `cv.pdf`를 새로 만들어 "Download PDF" 버튼에 연결합니다. 이 PDF는 배포할 때마다 만들어지므로 저장소에 따로 올리지 않습니다.

한글 이력서는 배포 때 자동으로 만들어지지 않습니다. 내용을 고쳤으면 PDF로 다시 만든 뒤 `cv_ko.pdf`라는 같은 이름(소문자)으로 덮어써서 push 합니다.

## 처음 한 번
Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 지정합니다.

## 배포가 실패했을 때
Actions 탭에서 실패한 실행을 열고 "Re-run jobs"를 누릅니다. PDF 단계는 웹 글꼴을 내려받지 못하면 엉뚱한 글꼴로 PDF를 만드는 대신 오류로 멈추도록 되어 있고, 실패한 동안 사이트는 이전 상태로 남습니다.
