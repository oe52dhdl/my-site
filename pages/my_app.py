
import streamlit as st
from datetime import date

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="나의 과제 관리 노트",
    page_icon="📚",
    layout="centered"
)

st.title("📚 나의 과제 관리 노트")
st.write("해야 할 과제를 등록하고 제출 일정을 관리해 보세요!")
st.divider()

# 2. 과제 목록 저장 공간 만들기
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# 3. 과제 등록 화면
st.subheader("✏️ 새로운 과제 등록")

with st.form("task_form"):

    task_name = st.text_input("과제 이름")
    subject = st.text_input("과목명")

    deadline = st.date_input(
        "제출 날짜",
        value=date.today()
    )

    importance = st.selectbox(
        "중요도",
        ["높음", "보통", "낮음"]
    )

    estimated_time = st.number_input(
        "예상 소요 시간 (분)",
        min_value=10,
        max_value=1000,
        value=60,
        step=10
    )

    submitted = st.form_submit_button("과제 등록하기")

    if submitted:

        if task_name.strip() == "" or subject.strip() == "":
            st.warning("과제 이름과 과목명을 입력해 주세요.")

        else:
            new_task = {
                "name": task_name,
                "subject": subject,
                "deadline": deadline,
                "importance": importance,
                "time": estimated_time,

                # [추가] 과제 완료 여부 저장
                "completed": False
            }

            st.session_state.tasks.append(new_task)

            st.success("과제가 등록되었습니다!")

st.divider()

# 4. 등록된 과제 목록 표시
st.subheader("📋 나의 과제 목록")

if len(st.session_state.tasks) == 0:

    st.info("아직 등록된 과제가 없습니다.")

else:

    importance_order = {
        "높음": 0,
        "보통": 1,
        "낮음": 2
    }

    sorted_tasks = sorted(
        st.session_state.tasks,
        key=lambda task: (
            task["deadline"],
            importance_order[task["importance"]]
        )
    )

    for index, task in enumerate(sorted_tasks):

        st.markdown(f"### {index + 1}. {task['name']}")

        st.write(f"📖 과목: {task['subject']}")
        st.write(f"📅 제출 날짜: {task['deadline']}")
        st.write(f"⭐ 중요도: {task['importance']}")
        st.write(f"⏱️ 예상 소요 시간: {task['time']}분")

        # [추가] 과제 완료 체크박스
        task["completed"] = st.checkbox(
            "과제 제출 완료",
            value=task["completed"],
            key=f"complete_{st.session_state.tasks.index(task)}"
        )

        # [추가] 완료 여부에 따라 다른 메시지 표시
        if task["completed"]:
            st.success("✅ 제출 완료된 과제입니다!")

        else:
            remaining_days = (
                task["deadline"] - date.today()
            ).days

            if remaining_days < 0:
                st.error("제출 기한이 지났습니다.")

            elif remaining_days == 0:
                st.warning("오늘까지 제출해야 합니다!")

            else:
                st.info(f"제출까지 {remaining_days}일 남았습니다.")

        st.divider()

# 5. 등록된 과제 개수 표시
st.subheader("📊 과제 현황")

total_tasks = len(st.session_state.tasks)

st.metric(
    label="등록된 과제",
    value=f"{total_tasks}개"
)

# [추가] 완료한 과제와 남은 과제 개수 계산
completed_tasks = sum(
    1 for task in st.session_state.tasks
    if task["completed"]
)

remaining_tasks = total_tasks - completed_tasks

col1, col2 = st.columns(2)

with col1:
    st.metric("✅ 완료한 과제", f"{completed_tasks}개")

with col2:
    st.metric("📝 남은 과제", f"{remaining_tasks}개")

# 6. 과제 전체 삭제 기능
if st.session_state.tasks:

    if st.button("전체 과제 삭제"):
        st.session_state.tasks = []
        st.rerun()

# 7. 마무리 문구
st.caption("계획적인 과제 관리로 여유로운 대학 생활을 만들어 보세요!")
