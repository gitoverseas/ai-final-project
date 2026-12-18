# 검증 실행 결과

- 원본 배포본 실행: 102행 중 분석 96행, 범위 밖 2행, 분류 11종.
- 공통 fix 이후: 분석 98행, 범위 밖 0행.
- 데이터 fix 이후: 분류 4종, 영어 4,556분, 총합 14,091분.
- refactor 전후 `python main.py` 표준출력: 동일(문자까지 0 차이).
- `python -m pytest -q`: 13 passed (테스트 함수 9개. `@pytest.mark.parametrize` 5건을 개별 실행으로 계산).
- `python main.py --subject English`: 영어만 출력.
- `python main.py --export output/summary.csv`: 과목별 결과 저장.

시험 수행 환경은 제작 환경이며 `pytest`의 외부 플러그인에서 향후 호환성 경고가 1건 나오는 것은 프로젝트 테스트 실패가 아닙니다.
