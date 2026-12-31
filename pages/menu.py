
import streamlit as st
import random
import os
from urllib.parse import quote

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="오늘 뭐 먹지?",
    page_icon="🍚",
    layout="centered"
)

st.title("🍚 오늘 뭐 먹지?")
st.write("점심 메뉴를 고르기 어려운 대학생을 위한 메뉴 추천 앱입니다!")
st.divider()

# 2. 메뉴 종류와 가격 설정
menu_dict = {
    "한식": {
        "제육볶음": 10000
    },
    "중식": {
        "짜장면": 8000
    },
    "일식": {
        "돈카츠": 11000
    },
    "분식": {
        "떡볶이": 6000,
        "김밥": 4500
    }
}

# 3. 모든 메뉴를 하나의 목록으로 합치기
all_menu = {}

for menus in menu_dict.values():
    all_menu.update(menus)

# 4. 메뉴 종류 선택
st.subheader("📋 어떤 종류의 음식이 먹고 싶나요?")

category = st.selectbox(
    "메뉴 종류 선택",
    ["전체", "한식", "중식", "일식", "분식"]
)

# 선택한 종류에 따라 메뉴 목록 가져오기
if category == "전체":
    selected_list = all_menu
else:
    selected_list = menu_dict[category]

# 5. 예산 입력
st.subheader("💰 오늘의 점심 예산")

budget = st.number_input(
    "예산을 입력하세요 (원)",
    min_value=0,
    value=10000,
    step=500
)

# 6. 선택 가능한 메뉴와 가격 표시
st.write("**선택 가능한 메뉴:**")

for menu, price in selected_list.items():
    st.write(f"🍴 {menu} - {price:,}원")

st.divider()

# 7. 메뉴 결과를 저장할 공간 만들기
if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = None

if "last_menu" not in st.session_state:
    st.session_state.last_menu = None

# 8. 메뉴 추천 기능
st.subheader("🎲 점심 메뉴 뽑기")

if st.button("메뉴 뽑기"):

    # 예산 이하인 메뉴만 선택 후보에 포함
    affordable_menus = {
        menu: price
        for menu, price in selected_list.items()
        if price <= budget
    }

    # 예산에 맞는 메뉴가 없는 경우
    if not affordable_menus:
        st.session_state.selected_menu = None
        st.warning("예산에 맞는 메뉴가 없습니다. 예산을 높여주세요!")

    else:
        # 직전에 나온 메뉴는 후보에서 제외
        available_menus = [
            menu
            for menu in affordable_menus
            if menu != st.session_state.last_menu
        ]

        # 선택 가능한 메뉴가 하나뿐이면 다시 포함
        if not available_menus:
            available_menus = list(affordable_menus.keys())

        # 무작위로 메뉴 선택
        selected_menu = random.choice(available_menus)

        # 선택한 메뉴 저장
        st.session_state.selected_menu = selected_menu
        st.session_state.last_menu = selected_menu

# 9. 저장된 메뉴 결과와 이미지 표시
if st.session_state.selected_menu is not None:

    menu = st.session_state.selected_menu
    price = all_menu[menu]

    st.subheader("오늘의 점심 메뉴는?")
    st.title(f"🍽️ {menu}")
    st.success(f"오늘 점심은 이 메뉴로 결정! ({price:,}원)")

    # my_image 폴더에서 메뉴 이름과 같은 이미지 파일 찾기
    image_path = os.path.join(
        os.path.dirname(__file__),
        "my_image",
        f"{menu}.png"
    )

    # 이미지 파일이 존재하면 화면에 표시
    if os.path.exists(image_path):
        st.image(
            image_path,
            caption=menu,
            use_container_width=True
        )
    else:
        st.warning(f"{menu} 이미지를 찾을 수 없습니다.")

    # 네이버 지도 검색 주소 만들기
    encoded_menu = quote(menu)

    naver_map_url = (
        "https://map.naver.com/p/search/" + encoded_menu
    )

    st.link_button(
        "📍 네이버 지도에서 찾기",
        naver_map_url
    )

st.divider()

# 10. 마무리 문구
st.caption("맛있는 점심 식사 하세요! 🍴")