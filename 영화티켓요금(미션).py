import streamlit as st

st.set_page_config(page_title="영화티켓 요금 안내", layout="centered")

st.title("🎬 영화티켓 요금 안내 프로그램")

# --- 요금표 HTML ---
table_html = """
<style>
    .movie-table-wrapper {
        margin: 20px 0 25px 0;
        display: flex;
        flex-direction: column;
        align-items: center;
    }
    .table-title {
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 10px;
        text-align: center;
    }
    .custom-movie-table {
        border-collapse: collapse;
        width: 100%;
        max-width: 650px;
        text-align: center;
        border: 2px solid #2b4c7e;
        font-size: 0.95rem;
    }
    .custom-movie-table th, .custom-movie-table td {
        border: 1px solid #7a9ec7;
        padding: 9px 6px;
    }
    .custom-movie-table th {
        background-color: #d8e8f8;
        color: #1a365d;
        font-weight: 600;
    }
    .custom-movie-table td {
        background-color: #f7faff;
        color: #1a202c;
    }
    .custom-movie-table .highlight {
        font-weight: 700;
        color: #0f3e6d;
    }
    .custom-movie-table .disabled {
        color: #a0aec0;
        background-color: #edf2f7;
    }
    .table-notes {
        max-width: 650px;
        width: 100%;
        margin-top: 12px;
        font-size: 0.92rem;
        color: #2d3748;
        line-height: 1.6;
        text-align: left;
    }
    .table-notes li {
        margin-bottom: 4px;
        list-style-type: square;
    }
</style>

<div class="movie-table-wrapper">
    <div class="table-title">&lt;영화티켓 요금&gt;</div>
    <table class="custom-movie-table">
        <tr>
            <th colspan="2" rowspan="2">구분</th>
            <th colspan="2">2D</th>
            <th rowspan="3">특별관<br>3D</th>
        </tr>
        <tr>
            <th>청소년<br><span style="font-size: 0.82rem; font-weight: normal;">(~19세)</span></th>
            <th>어른<br><span style="font-size: 0.82rem; font-weight: normal;">(20세~)</span></th>
        </tr>
        <tr>
            <th style="width: 18%;">시간</th>
            <th style="width: 22%;">요일</th>
            <th style="width: 20%;">요금</th>
            <th style="width: 20%;">요금</th>
        </tr>
        <tr>
            <th>조조<br><span style="font-size: 0.8rem; font-weight: normal;">(10:00 이전)</span></th>
            <td>-</td>
            <td class="highlight">8,000</td>
            <td class="highlight">10,000</td>
            <td class="disabled">-</td>
        </tr>
        <tr>
            <th rowspan="2">일반<br><span style="font-size: 0.8rem; font-weight: normal;">(10:00 이후)</span></th>
            <td>평일( 월 ~ 목 )</td>
            <td class="highlight">13,000</td>
            <td class="highlight">15,000</td>
            <td rowspan="2" class="highlight" style="font-size: 1.1rem; vertical-align: middle;">35,000</td>
        </tr>
        <tr>
            <td>주말( 금 ~ 일 )</td>
            <td class="highlight">15,000</td>
            <td class="highlight">17,000</td>
        </tr>
    </table>
    <div class="table-notes">
        <ul>
            <li>총 인원수(청소년, 어른) 4인 이상: <b>총금액의 15% 할인</b></li>
            <li>제휴카드 결제: <b>총금액의 20% 할인 (중복할인 불가)</b></li>
        </ul>
    </div>
</div>
"""

st.markdown(table_html, unsafe_allow_html=True)
st.markdown("---")

# --- 예매 조건 입력 ---
st.subheader("🎟️ 예매 정보 입력")

# 1. 시간대 먼저 선택
time_slot = st.radio("시간대를 선택하세요", ["조조 (10:00 이전)", "일반 (10:00 이후)"], horizontal=True)

theater_type = "2D"
day_type = "평일"

# 2. 시간대에 따른 상영관 및 요일 선택 제어
if "조조" in time_slot:
    st.info("💡 조조 시간대에는 특별관을 운영하지 않으므로 자동으로 **2D**로 적용됩니다. (요일 구분 없음)")
else:
    col_theater, col_day = st.columns(2)
    with col_theater:
        theater_type = st.radio("상영관 선택", ["2D", "특별관 3D"], horizontal=True)
    with col_day:
        if theater_type == "2D":
            day_type = st.selectbox("요일 선택", ["평일 (월~목)", "주말 (금~일)"])
        else:
            st.write("")
            st.info("특별관 3D는 평일/주말 동일 요금이 적용됩니다.")

# 3. 인원 수 입력
col_youth, col_adult = st.columns(2)
with col_youth:
    youth_count = st.number_input("청소년 (~19세)", min_value=0, value=0, step=1)
with col_adult:
    adult_count = st.number_input("어른 (20세~)", min_value=0, value=0, step=1)

total_people = youth_count + adult_count

# 4. 제휴 할인 체크
use_card = st.checkbox("제휴카드 결제 (20% 할인 적용)")

# --- 요금 계산 로직 ---
def calculate_price():
    if total_people == 0:
        return 0, 0, 0, 0, "선택된 인원이 없습니다."

    # 1) 기본 금액 계산
    if theater_type == "특별관 3D":
        base_total = total_people * 35000
    else:
        if "조조" in time_slot:
            youth_price, adult_price = 8000, 10000
        else:
            if "평일" in day_type:
                youth_price, adult_price = 13000, 15000
            else:
                youth_price, adult_price = 15000, 17000
        base_total = (youth_count * youth_price) + (adult_count * adult_price)

    # 2) 할인율 계산 (중복할인 불가)
    discount_rate = 0.0
    discount_info = "할인 미적용"

    if use_card:
        discount_rate = 0.20
        discount_info = "제휴카드 20% 할인"
    elif total_people >= 4:
        discount_rate = 0.15
        discount_info = "4인 이상 단체 15% 할인"

    discount_amount = int(base_total * discount_rate)
    final_price = base_total - discount_amount

    return base_total, discount_rate, discount_amount, final_price, discount_info

# --- 결과 출력 ---
if st.button("요금 계산하기", type="primary", use_container_width=True):
    if total_people == 0:
        st.warning("관람 인원을 최소 1명 이상 입력해 주세요.")
    else:
        base_total, discount_rate, discount_amount, final_price, discount_info = calculate_price()

        st.markdown("---")
        st.subheader("🧾 계산 결과")
        col1, col2, col3 = st.columns(3)
        col1.metric("총 관람 인원", f"{total_people}명", f"청소년 {youth_count} / 어른 {adult_count}")
        col2.metric("기본 금액", f"{base_total:,}원")
        col3.metric("최종 결제 금액", f"{final_price:,}원", f"-{discount_amount:,}원")

        st.caption(f"적용 할인: **{discount_info}** (중복할인 불가)")