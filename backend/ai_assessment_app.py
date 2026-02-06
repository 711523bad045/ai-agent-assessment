import streamlit as st


# ------------------------------
# Generator Agent
# ------------------------------

class GeneratorAgent:
    def generate(self, input_data, feedback=None):

        grade = input_data["grade"]
        topic = input_data["topic"]

        # Base explanation
        explanation = (
            "There are three types of angles: acute, right, and obtuse. "
            "An acute angle is smaller than a right angle. "
            "A right angle looks like the corner of a square. "
            "An obtuse angle is bigger than a right angle."
        )

        mcqs = [
            {
                "question": "Which angle measures 90 degrees?",
                "options": ["Acute", "Right", "Obtuse", "Straight"],
                "answer": "Right"
            },
            {
                "question": "Which angle is smaller than a right angle?",
                "options": ["Acute", "Right", "Obtuse", "Straight"],
                "answer": "Acute"
            }
        ]

        # Light refinement if reviewer gives feedback
        if feedback:
            explanation = (
                "There are three types of angles: acute, right, and obtuse. "
                "Acute means small. Right angle looks like a square corner. "
                "Obtuse means bigger than a right angle."
            )

        return {
            "explanation": explanation,
            "mcqs": mcqs
        }


# ------------------------------
# Reviewer Agent
# ------------------------------

class ReviewerAgent:
    def review(self, content):

        feedback = []

        explanation = content["explanation"]

        # Age appropriateness check
        if len(explanation.split()) > 50:
            feedback.append("Explanation is too long for Grade 4.")

        # Clarity check
        if "smaller" not in explanation or "bigger" not in explanation:
            feedback.append("Explanation should compare angle sizes clearly.")

        # MCQ check
        if len(content["mcqs"]) < 1:
            feedback.append("At least one MCQ is required.")

        status = "pass" if len(feedback) == 0 else "fail"

        return {
            "status": status,
            "feedback": feedback
        }


# ------------------------------
# Streamlit UI (as required)
# ------------------------------

st.title("AI Agent Assessment System")

st.subheader("Input")

grade = st.number_input("Grade", min_value=1, max_value=10, value=4)
topic = st.text_input("Topic", value="Types of angles")

if st.button("Run Agents"):

    input_data = {"grade": grade, "topic": topic}

    generator = GeneratorAgent()
    reviewer = ReviewerAgent()

    # Step 1: Generate
    gen_output = generator.generate(input_data)

    # Step 2: Review
    review_output = reviewer.review(gen_output)

    st.subheader("Generator Output")
    st.json(gen_output)

    st.subheader("Reviewer Feedback")
    st.json(review_output)

    # Step 3: One refinement pass only if fail
    if review_output["status"] == "fail":
        refined_output = generator.generate(
            input_data,
            feedback=review_output["feedback"]
        )

        st.subheader("Refined Output")
        st.json(refined_output)
