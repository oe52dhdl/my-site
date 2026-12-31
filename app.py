
import streamlit as st
import os

# ==================================
# 1. 웹페이지 기본 설정
# ==================================

st.set_page_config(
    page_title="민수의 디지털 명함",
    page_icon="💳",
    layout="wide"
)

# ==================================
# 2. 왼쪽 사이드바
# ==================================

st.sidebar.title("💳 민수의 명함")

# 프로필 사진 경로
image_path = os.path.join(
    os.path.dirname(__file__),
    "profile.png"
)

# 사진이 있으면 표시, 없으면 이모지 표시
if os.path.exists(image_path):
    st.sidebar.image(image_path, width=200)
else:
    st.sidebar.title("🙋")

st.sidebar.divider()

# 보는 사람
st.sidebar.subheader("👋 보는 사람")
st.sidebar.write("동아리 선배님")

# 슬로건
st.sidebar.subheader("✨ 나의 슬로건")
st.sidebar.write("새로운 도전을 즐기는 사람")

st.sidebar.divider()

# MBTI 및 성격
st.sidebar.subheader("🧩 나의 성격")
st.sidebar.write("MBTI: ENFP")
st.sidebar.write("긍정적 · 호기심 · 도전 정신")

st.sidebar.divider()

from pathlib import Path
st.divider()
st.header("내가 만든 앱")
col1, col2, col3 = st.columns(3)
card1 = col1.container(border=True)
card1.subheader("오늘 뭐 먹지?")
card1.write("점심 메뉴를 대신 골라 줍니다.")
card1.page_link("pages/menu.py", label="앱 열기")
card2 = col2.container(border=True)
card2.subheader("업다운 게임")
card2.write("7번 안에 숫자를 맞혀 보세요!")
card2.page_link("pages/updown.py", label="앱 열기")
card3 = col3.container(border=True)
card3.subheader("나의 과제 관리 노트")
card3.write("과제를 등록하고 제출 일정을 관리합니다.")
card3.page_link("pages/my_app.py", label="앱 열기")

st.divider()
st.header("내가 만든 영상")
video_path = Path(__file__).parent / "my_video.mp4"
if video_path.exists():
    st.video(str(video_path))
else:
    st.info("my_video.mp4 파일을 준비해 주세요.")
st.caption("AI(Google Flow)로 만든 영상입니다.")
st.divider()
# ==================================
# 3. 본문 제목
# ==================================

st.title("민수의 디지털 명함")

st.caption("새로운 경험과 배움을 기록하는 공간")

st.divider()

# ==================================
# 4. 본문 2열 구성 (2:1 비율)
# ==================================

left_col, right_col = st.columns([2, 1])

# ==================================
# 5. 왼쪽 영역
# ==================================

with left_col:

    # 자기소개
    st.header("🙋 나를 소개합니다")

    st.write(
        "안녕하세요! 저는 새로운 경험과 배움을 좋아하는 민수입니다."
    )

    st.write(
        "다양한 사람들과 소통하며 함께 성장하는 것을 목표로 하고 있습니다."
    )

    st.divider()

    # 취미
    st.header("🎯 나의 취미")

    st.markdown("""
    - ✈️ 여행하기
    - 📷 사진 촬영하기
    - 🍽️ 맛집 탐방하기
    """)

# ==================================
# 6. 오른쪽 영역
# ==================================

with right_col:

    # 좋아하는 영상
    st.header("🎬 내가 좋아하는 영상")

    st.write("다양한 영상과 재미있는 콘텐츠를 즐깁니다.")

    st.video("https://youtu.be/zMvomwFfx44?si=B97edX7Gr9O9fn2r")

    st.divider()

    # 인스타그램
    st.header("📱 나의 인스타그램")

    st.write("일상의 다양한 모습을 공유합니다.")

    st.link_button(
        "인스타그램 구경가기",
        "https://www.instagram.com/"
    )

# ==================================
# 7. 응원 버튼 기능 [추가된 기능]
# ==================================

st.divider()

st.header("🎈 민수를 응원해 주세요!")

st.write("버튼을 누르면 응원의 풍선이 나타납니다.")

# 응원 버튼 생성
if st.button("🎉 민수 응원하기"):

    # 버튼을 누르면 풍선 애니메이션 실행
    st.balloons()

    # 응원 메시지 출력
    st.success("응원해 주셔서 감사합니다! 오늘도 힘내겠습니다! 💜")

# ==================================
# 8. 페이지 마지막
# ==================================

st.divider()

st.caption("© 2026 민수의 디지털 명함")
