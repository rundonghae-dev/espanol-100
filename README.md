# Español 100

하루 한 과, 100일 동안 스페인어 기초를 익히는 웹페이지예요. 두 사람(이동해, 박설하)의 진도를 따로 저장하고, 폰끼리 실시간으로 동기화해요.

- 화면: GitHub Pages
- 동기화: Cloud Firestore (`espanol100-dh` 프로젝트, 서울 리전)

## 파일

- `src/app.html`: 앱 원본. Claude 아티팩트로도 그대로 돌아가요.
- `index.html`: 웹용 빌드. `src/app.html`에 Firestore 연결을 붙인 거예요. 직접 고치지 말고 다시 만들어요.
- `firestore.rules`: `progress/donghae`, `progress/seolha` 두 문서만 읽고 쓸 수 있게 막는 규칙.

## 고친 뒤 다시 올리기

```bash
python3 tools/make_web.py
git commit -am "Update" && git push
```

규칙을 바꿨다면:

```bash
npx firebase-tools deploy --only firestore:rules
```
