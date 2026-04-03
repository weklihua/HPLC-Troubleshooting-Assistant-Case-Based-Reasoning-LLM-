
import streamlit as st
from cases_hplc import CASES
from cbr_hplc import (retrieve_top_k, llm_adapt_answer,)

st.set_page_config(
    page_title="HPLC Troubleshooting CBR",
    layout="wide"
)

st.title("HPLC Troubleshooting Assistant (Case-Based Reasoning)")

st.markdown(
    """
    This tool uses a **case-based reasoning** approach for HPLC troubleshooting.

    - The case base is derived from an HPLC troubleshooting guide from MilliporeSigma.
    - You describe your issue in free text.
    - The system:
    1. Retrieves the most similar past cases using text similarity.
    2. Uses an LLM to adapt those cases into a tailored recommendation.
    """
)

st.subheader("CBR text search")

st.markdown(
    """
    Describe your chromatographic problem in your own words, e.g.:

    - *"Baseline is very wavy and gets worse when the AC turns on"*  
    - *"Gradual retention time drift toward shorter RTs over the sequence"*  
    - *"High backpressure that doesn't change when I remove the column"*
    """
)

query_text = st.text_area(
    "Describe the problem:",
    height=150,
    placeholder="Type your HPLC problem here..."
)

k = st.slider("Number of similar cases to consider (k):", 1, 10, 5)

if st.button("Retrieve cases and generate recommendation"):
    if not query_text.strip():
        st.warning("Please enter a description of the problem.")
    else:
        results = retrieve_top_k(CASES, query_text, k=k)

        if not results:
            st.error(
                "No similar cases found in the current knowledge base. "
                "Try different wording."
            )
        else:
            st.markdown("### Retrieved similar cases")

            for idx, (sim, case) in enumerate(results, start=1):
                with st.expander(
                    f"{idx}. {case['id']} – {case['short_name']} "
                    f"(similarity = {sim:.2f})",
                    expanded=(idx == 1)
                ):
                    st.markdown(f"**Category:** {case['category']}")
                    st.markdown(f"**Details:** {case['details']}")
                    st.markdown("**Recommended actions in this case:**")
                    for step in case["actions"]:
                        st.markdown(f"- {step}")

            # LLM-based
            with st.spinner("Generating LLM-based recommendation..."):
                adapted = llm_adapt_answer(query_text, results)

            st.markdown("### LLM-based troubleshooting recommendation")
            st.markdown(adapted)
