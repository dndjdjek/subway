# 🚇 서울 지하철 승하차 인원 분석 대시보드

서울시 열린데이터광장의 **카드교통 승하차 통계 API(`CardSubwayStatsNew`)**를 활용하여, 사용자가 선택한 날짜의 서울 지하철 역별·호선별 승하차 인원 현황을 실시간으로 조회하고 시각화하는 **Streamlit 웹 애플리케이션**입니다.

---

## ✨ 주요 기능

1. **날짜별 데이터 조회**
   - 사이드바의 캘린더 위젯을 통해 원하는 사용일자를 선택하면 해당 날짜의 API 데이터를 자동으로 호출합니다.
2. **데이터 품질 및 기본 정보 요약**
   - 수집된 총 역/노선 수, 결측치(Null) 개수, 중복 행 개수를 즉시 확인하여 데이터 상태를 점검합니다.
3. **핵심 통계 및 TOP 3 순위 도출**
   - 전체 역의 최대, 최소, 평균 총승객수를 계산하여 출력합니다.
   - 환승역을 통합한 **역명 기준 총승객수 상위 3개 역**을 순위별로 보여줍니다.
4. **이중 축(Dual-Axis) 복합 차트 시각화**
   - `역명(호선명)` 기준 총승객수 상위 10개 항목을 추출합니다.
   - 막대 그래프(총승객수)와 꺾은선 그래프(승차총승객수, 하차총승객수)를 결합한 차트로 이용 추이를 직관적으로 비교할 수 있습니다.
5. **앱 내 문서 뷰어 지원**
   - 우측 상단 문서 버튼(`📄`)을 통해 대시보드 내에서 `README.md` 내용을 바로 열람하고 다운로드할 수 있습니다.

---

## 🛠️ 기술 스택

- **Language:** Python 3.8+
- **Web Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Matplotlib
- **API Communication:** Requests

---

## 🚀 설치 및 실행 방법

### 1. 저장소 클론 (Clone)
```bash
git clone https://github.com/사용자아이디/저장소이름.git
cd 저장소이름
```

### 2. 필수 패키지 설치
프로젝트 실행에 필요한 라이브러리를 설치합니다.
```bash
pip install streamlit pandas numpy matplotlib requests python-dotenv
```
> **참고:** 차트 내 한글 깨짐 방지를 위해 실행 환경에 `NanumGothic`(나눔고딕) 폰트가 설치되어 있어야 합니다.

### 3. 서울시 공공데이터 API 인증키 설정
이 프로젝트는 `st.secrets`를 사용하여 API 인증키를 관리합니다. 프로젝트 루트 경로에 `.streamlit` 폴더를 만들고 `secrets.toml` 파일을 생성한 뒤 발급받은 인증키를 입력하세요.

**`.streamlit/secrets.toml`**
```toml
seoulkey = "여기에_발급받은_서울시_열린데이터광장_인증키를_입력하세요"
```
> ⚠️ **보안 주의:** GitHub에 코드를 업로드할 때 `.streamlit/secrets.toml` 파일이 노출되지 않도록 `.gitignore` 파일에 반드시 추가해 주세요.

### 4. 애플리케이션 실행
```bash
streamlit run subway.py
```

---

## 📂 디렉토리 구조

```text
├── .streamlit/
│   └── secrets.toml      # API 인증키 보관 (Git 제외 대상)
├── subway.py             # 메인 Streamlit 애플리케이션 코드
└── README.md             # 프로젝트 설명 문서
```

---

## 📊 데이터 출처

- **제공 기관:** 서울특별시 (서울 열린데이터광장)
- **데이터셋:** 서울시 지하철호선별 역별 승하차 인원 정보 (`CardSubwayStatsNew`)