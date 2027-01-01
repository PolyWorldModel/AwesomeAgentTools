[English](../../CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [日本語](CONTRIBUTING.ja.md) · **한국어**

# AwesomeAgentTools에 기여하기

깨진 링크나 더 나은 대안, 목록에 없는 도구를 발견하셨나요? 이슈를 열고 공식 링크와 도구로 해결할 수 있는 작업을 알려 주세요. 기존 항목을 수정할 때는 도구 이름도 적어 주세요.

## 풀 리퀘스트 보내기

1. [catalog.json](../../catalog.json)에서 이미 등록된 도구인지 확인합니다.
2. 한 번에 항목 하나를 추가하거나 수정합니다. 도구를 고르는 데 도움이 되는 짧은 설명을 작성하세요. 해당 프로젝트와 관련이 있다면 풀 리퀘스트에 밝혀 주세요.
3. 도구를 추가하거나 이름 또는 용도를 변경할 때는 `i18n/zh-CN.json`, `i18n/ja.json`, `i18n/ko.json`의 `uses` 항목도 업데이트하세요. 키는 `catalog.json`에 있는 도구 이름과 정확히 일치해야 합니다.
4. `python build.py`와 `python build.py --check`를 실행한 뒤 변경된 원본 파일과 생성된 파일을 풀 리퀘스트에 포함하세요.

## 웹사이트 미리 보기

프로젝트 루트 디렉터리에서 Python 가상 환경을 활성화한 뒤 다음 명령을 실행합니다.

```sh
python -m pip install -r site/requirements.txt
python site/generate.py
```

브라우저에서 `_site/index.html`을 엽니다.
