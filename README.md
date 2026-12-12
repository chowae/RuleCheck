# RuleCheck

## 프로젝트 소개

RuleCheck는 AI 모델과 외부 AI API 없이 동작하는
규칙 기반 보안 점검 기록 분석 및 영향도 평가 도구이다.

GitHub Security Lab의 SecLab Taskflow Agent에서
외부 작업 정의 및 단계별 분석 구조를 참고하여
독립적인 비AI 분석 프로그램으로 개발하였다.

## 프로젝트 유형

6번 바이브 AI제거형

## 개발 목적

- AI 모델 및 외부 API 의존성 제거
- 분석 결과의 일관성 및 재현성 확보
- 명시적인 판단 근거 제공
- 증거 부족에 대한 판단 보류
- 보안 점검 결과 및 영향도 분석 자동화

## 주요 기능

- 외부 JSON 기반 보안 점검 규칙 관리
- 사용자 지정 점검 데이터 입력
- 입력 데이터 검증 및 예외 처리
- 데이터 정규화
- 규칙 기반 보안 분석
- 판단 근거 및 입력 증거 출력
- 잠재적 영향 및 대응 방안 제공
- 대상별 분석 결과 비교
- JSON 및 HTML 보고서 생성
- 정확도, 오탐률, 미탐률 측정
- 혼동행렬 및 성능 평가 시각화

## 실행 환경

- Kali Linux
- Python 3.13.12
- Git 2.53.0
- Python 기본 라이브러리 사용
- 별도의 AI API 키 불필요

## 실행 방법

일반 분석:

    python3 main.py -i samples/demo.json -o reports/demo

성능 평가:

    python3 benchmark.py

전체 단위 테스트:

    python3 -m unittest discover -s tests -v

## 보고서 확인

일반 분석 보고서:

    firefox reports/demo/report.html

성능 평가 보고서:

    firefox reports/benchmark/evaluation.html

## 실험 결과

- 보안 점검 규칙: 6개
- 가상 평가 데이터: 30건
- 분류 정확도: 100%
- 오탐률: 0%
- 미탐률: 0%
- 분석 가능 비율: 73.33%
- 단위 테스트: 38개 통과
- 반복 실행: 100회
- 결과 일관성 확인

## 한계점

본 프로그램은 확보된 보안 점검 기록을 분석하는
오프라인 도구이며 자동 공격 기능은 포함하지 않는다.

실험 결과는 사전에 정답을 정의한 가상 데이터에
대한 분류 성능으로 실제 취약점 탐지 성능과는 다르다.

참고 오픈소스와의 실제 실행 성능 비교 및
Victim 3개에 대한 검증은 아직 수행하지 않았다.

## AI 활용 범위

ChatGPT를 설계, 코드 작성, 오류 수정 및
기능 개선 과정에서 활용하였다.

프로그램 실행 과정에서는 AI를 사용하지 않는다.

## AI 및 비AI 분류 성능 비교

동일한 가상 보안 점검 데이터 30개 항목을 사용하여
RuleCheck와 ChatGPT의 분류 결과를 비교하였다.

| 평가 항목 | RuleCheck | ChatGPT |
|---|---:|---:|
| 정확도 | 100% | 100% |
| 정밀도 | 100% | 100% |
| 재현율 | 100% | 100% |
| F1-Score | 100% | 100% |
| 오탐률 | 0% | 0% |
| 미탐률 | 0% | 0% |
| 분석 가능 비율 | 73.33% | 73.33% |
| 실행 시 AI 모델 | 미사용 | 사용 |

### 비교 평가 실행

    python3 compare_llm.py

### 비교 보고서 확인

    firefox reports/llm_comparison/comparison.html

### 검증 결과

- 전체 단위 테스트 44개 통과
- ChatGPT 3회 분류 결과 일치
- RuleCheck와 ChatGPT의 분류 결과 일치
- 외부 AI API 없이 비교 평가 재현 가능

자세한 실험 과정 및 한계는
[AI 및 비AI 비교 실험 문서](docs/LLM_COMPARISON.md)를 참고한다.
