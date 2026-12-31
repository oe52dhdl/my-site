
import streamlit as st
import random

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="업다운 숫자 게임",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 업다운 숫자 맞히기")
st.write("컴퓨터가 생각한 숫자를 맞혀보세요!")
st.divider()

# 2. 난이도 설정
difficulty_settings = {
    "쉬움": {
        "min": 1,
        "max": 50,
        "chances": 8
    },
    "보통": {
        "min": 1,
        "max": 100,
        "chances": 7
    },
    "어려움": {
        "min": 1,
        "max": 500,
        "chances": 9
    }
}

# 3. 세션 상태 초기화
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "보통"

if "answer" not in st.session_state:
    st.session_state.answer = random.randint(1, 100)

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "history" not in st.session_state:
    st.session_state.history = []

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "won" not in st.session_state:
    st.session_state.won = False

if "best_records" not in st.session_state:
    st.session_state.best_records = {
        "쉬움": None,
        "보통": None,
        "어려움": None
    }

# 4. 게임 초기화 함수
def reset_game(difficulty):
    settings = difficulty_settings[difficulty]

    st.session_state.difficulty = difficulty
    st.session_state.answer = random.randint(
        settings["min"],
        settings["max"]
    )
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.won = False

# 5. 난이도 선택
st.subheader("⚙️ 난이도 선택")

selected_difficulty = st.selectbox(
    "게임 난이도를 선택하세요.",
    ["쉬움", "보통", "어려움"],
    index=["쉬움", "보통", "어려움"].index(
        st.session_state.difficulty
    )
)

# 난이도가 변경되면 새 게임 시작
if selected_difficulty != st.session_state.difficulty:
    reset_game(selected_difficulty)
    st.rerun()

# 현재 난이도 설정 가져오기
settings = difficulty_settings[st.session_state.difficulty]

min_number = settings["min"]
max_number = settings["max"]
max_chances = settings["chances"]

st.info(
    f"현재 난이도: {st.session_state.difficulty} "
    f"| 숫자 범위: {min_number}~{max_number} "
    f"| 기회: {max_chances}번"
)

st.divider()

# 6. 남은 기회 표시
st.subheader("❤️ 남은 기회")

remaining = max_chances - st.session_state.attempts

hearts = "❤️ " * remaining
empty_hearts = "🖤 " * (max_chances - remaining)

st.markdown(f"### {hearts}{empty_hearts}")

st.write(
    f"사용한 기회: {st.session_state.attempts} / {max_chances}"
)

st.divider()

# 7. 숫자 입력
st.subheader("🔢 숫자를 입력하세요.")

if not st.session_state.game_over:

    guess = st.number_input(
        f"{min_number}부터 {max_number} 사이의 숫자",
        min_value=min_number,
        max_value=max_number,
        value=min_number,
        step=1,
        key="guess_input"
    )

    # 확인 버튼
    if st.button("확인", use_container_width=True):

        # 입력 횟수 증가
        st.session_state.attempts += 1

        # 정답과 입력값 비교
        if guess < st.session_state.answer:

            hint = "UP ⬆️"
            st.info("UP! 더 큰 숫자입니다.")

        elif guess > st.session_state.answer:

            hint = "DOWN ⬇️"
            st.info("DOWN! 더 작은 숫자입니다.")

        else:

            hint = "정답 🎉"
            st.session_state.won = True
            st.session_state.game_over = True

            # 최고 기록 갱신
            best = st.session_state.best_records[
                st.session_state.difficulty
            ]

            if best is None or st.session_state.attempts < best:
                st.session_state.best_records[
                    st.session_state.difficulty
                ] = st.session_state.attempts

            st.success(
                f"정답입니다! {st.session_state.attempts}번 만에 맞혔습니다!"
            )

        # 입력 기록 저장
        st.session_state.history.append({
            "number": guess,
            "hint": hint
        })

        # 기회를 모두 사용했는지 확인
        if (
            not st.session_state.won
            and st.session_state.attempts >= max_chances
        ):
            st.session_state.game_over = True
            st.error(
                f"기회를 모두 사용했습니다. 정답은 "
                f"{st.session_state.answer}입니다."
            )

        st.rerun()

else:

    # 게임 종료 메시지
    if st.session_state.won:
        st.success("게임을 클리어했습니다! 🎉")
    else:
        st.error(
            f"게임 종료! 정답은 {st.session_state.answer}입니다."
        )

# 8. 입력 기록 표시
st.divider()
st.subheader("📝 입력 기록")

if st.session_state.history:

    for index, record in enumerate(
        st.session_state.history,
        start=1
    ):
        st.write(
            f"{index}번째 시도: "
            f"**{record['number']}** → {record['hint']}"
        )

else:
    st.write("아직 입력한 숫자가 없습니다.")

# 9. 난이도별 최고 기록 표시
st.divider()
st.subheader("🏆 난이도별 최고 기록")

for difficulty, record in st.session_state.best_records.items():

    if record is None:
        st.write(f"**{difficulty}:** 아직 기록이 없습니다.")

    else:
        st.write(f"**{difficulty}:** {record}번")

# 10. 다시 하기 버튼
st.divider()

if st.button("🔄 다시 하기", use_container_width=True):

    reset_game(st.session_state.difficulty)
    st.rerun()

st.caption("적은 횟수로 정답을 맞혀 최고 기록에 도전하세요!")
