import datetime

from pathlib import Path
import dotenv
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import streamlit as st


인증키 = st.secrets["seoulkey"]

plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False

st.set_page_config(page_title="서울 지하철 승하차 분석", layout="wide")

readme_path = Path("README.md")
if not readme_path.exists():
    readme_path.write_text(
        "# 서울 지하철 승하차 인원 분석\n\n"
        "서울시 열린데이터광장 카드교통 승하차 통계 API(`CardSubwayStatsNew`)를 사용하여 "
        "선택한 날짜의 지하철 이용 현황을 분석하고 시각화하는 Streamlit 앱입니다.\n\n"
        "## 주요 기능\n"
        "- 사이드바 달력에서 조회할 사용일자 선택\n"
        "- 수집 데이터 건수, 결측치, 중복 행 확인\n"
        "- 총승객수 최대/최소/평균 통계 및 역명 기준 상위 3개 역 출력\n"
        "- 역명(호선명) 기준 상위 10개 항목 승·하차 및 총승객수 차트 시각화\n",
        encoding="utf-8",
    )

with st.sidebar:
    selected_date = st.date_input("사용일자 선택", value=datetime.date(2026, 1, 1))

top_left, top_right = st.columns([10, 1])

with top_left:
    st.markdown("<h1 style='text-align: center;'>서울 지하철 승하차 인원 분석</h1>", unsafe_allow_html=True)

with top_right:
    if st.button("📄", help="README.md 열기"):
        st.session_state["show_readme"] = not st.session_state.get("show_readme", False)

if st.session_state.get("show_readme", False):
    with st.expander("README.md 보기", expanded=True):
        st.markdown(readme_path.read_text(encoding="utf-8"))
        st.download_button(
            label="README.md 다운로드",
            data=readme_path.read_text(encoding="utf-8"),
            file_name="README.md",
            mime="text/markdown",
        )

with st.expander("프로젝트 설명서 보기(클릭해보세요)"):
    st.write("서울시 열린데이터광장 카드교통 승하차 통계 API를 활용해 선택한 날짜의 지하철 이용 현황을 조회합니다.")
    st.write("수집된 데이터의 기본 정보와 총승객수 통계, 역명 기준 상위 3개 역을 요약해 보여줍니다.")
    st.write("역명(호선명) 기준 상위 10개 항목의 총승객수 및 승·하차 인원 추이를 시각화합니다.")
    st.write("README.md에서 더 자세하게 볼수있어요.")

st.divider()

use_ymd = selected_date.strftime("%Y%m%d")
formatted_date = f"{use_ymd[:4]}년 {use_ymd[4:6]}월 {use_ymd[6:8]}일"

left_col, right_col = st.columns([3, 1])

with right_col:
    st.info(f"선택한 사용일자: {formatted_date} ({use_ymd})")

with left_col:
    url = f"http://openapi.seoul.go.kr:8088/{인증키}/json/CardSubwayStatsNew/1/1000/{use_ymd}"
    response = requests.get(url)
    data = response.json()

    rows = data.get("CardSubwayStatsNew", {}).get("row", []) if isinstance(data, dict) else []

    if not rows:
        st.warning("해당 사용일자의 데이터가 없습니다. 다른 날짜를 선택해주세요.")
    else:
        df = pd.DataFrame(rows)
        df["GTON_TNOPE"] = pd.to_numeric(df["GTON_TNOPE"], errors="coerce")
        df["GTOFF_TNOPE"] = pd.to_numeric(df["GTOFF_TNOPE"], errors="coerce")

        st.subheader("[데이터 기본 정보]")
        st.write(f"총 수집된 역/노선 수: {len(df):,} 개")
        st.write(f"결측치 : {df.isnull().sum().sum():,} 개")
        st.write(f"중복 행 : {df.duplicated().sum():,} 개")

        df["총승객수"] = df["GTON_TNOPE"] + df["GTOFF_TNOPE"]

        st.subheader("[총승객수 통계 요약]")
        st.write(f"최대 총승객수: {df['총승객수'].max():,.0f} 명")
        st.write(f"최소 총승객수: {df['총승객수'].min():,.0f} 명")
        st.write(f"평균 총승객수: {df['총승객수'].mean():,.0f} 명")

        top3 = df.groupby("SBWY_STNS_NM")["총승객수"].sum().sort_values(ascending=False).head(3)
        st.subheader("[역명별 총승객수 상위 3개 역]")
        for rank, (station, total) in enumerate(top3.items(), start=1):
            st.write(f"{rank}위. {station} : {total:,.0f}명")

        df["역명(호선명)"] = df["SBWY_STNS_NM"] + "(" + df["SBWY_ROUT_LN_NM"] + ")"
        grouped = df.groupby("역명(호선명)", as_index=False)[["GTON_TNOPE", "GTOFF_TNOPE", "총승객수"]].sum()
        top10 = grouped.sort_values(by="총승객수", ascending=False).head(10)

        fig, ax1 = plt.subplots(figsize=(14, 7))

        x = np.arange(len(top10))
        ax1.bar(x, top10["총승객수"], width=0.8, color="skyblue", label="총승객수")
        ax1.set_ylabel("총승객수")
        ax1.yaxis.grid(True)

        ax2 = ax1.twinx()
        ax2.plot(x, top10["GTON_TNOPE"], marker="o", color="darkorange", label="승차총승객수")
        ax2.plot(x, top10["GTOFF_TNOPE"], marker="s", color="blue", label="하차총승객수")
        ax2.set_ylabel("승하차 승객수")
        ax2.set_yticks(np.arange(0, 140001, 20000))
        ax2.set_ylim(0, 140000)

        ax1.set_xticks(x)
        ax1.set_xticklabels(top10["역명(호선명)"], rotation=45, ha="right")

        handles1, labels1 = ax1.get_legend_handles_labels()
        handles2, labels2 = ax2.get_legend_handles_labels()
        ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper right")

        plt.title(f"[{formatted_date}] 지하철 역명(호선명) 기준 승하차 인원 상위 10개 항목")

        plt.tight_layout()
        st.pyplot(fig)