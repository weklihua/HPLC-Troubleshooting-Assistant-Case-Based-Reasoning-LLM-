
from typing import List, Dict, Any, Tuple
import math
import re
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() 

def get_categories(cases: List[Dict[str, Any]]) -> List[str]:
    return sorted(sorted({c["category"] for c in cases}), key=str.lower)


def get_cases_by_category(cases: List[Dict[str, Any]], category: str) -> List[Dict[str, Any]]:
    return [c for c in cases if c["category"] == category]


def _tokenize(text: str) -> List[str]:
    text = text.lower()
    tokens = re.split(r"[^a-z0-9]+", text)
    return [t for t in tokens if t]


def build_case_text(case: Dict[str, Any]) -> str:
    parts = [
        case.get("short_name", ""),
        case.get("details", ""),
        " ".join(case.get("symptom_keywords", [])),
        " ".join(case.get("actions", [])),
        case.get("category", ""),
        case.get("problem_type", "")
    ]
    return " ".join(parts)


def compute_similarity(query_text: str, case: Dict[str, Any]) -> float:

    if not query_text.strip():
        return 0.0

    q_tokens = _tokenize(query_text)
    c_tokens = _tokenize(build_case_text(case))

    if not q_tokens or not c_tokens:
        return 0.0

    q_set = set(q_tokens)
    c_set = set(c_tokens)

    inter = len(q_set & c_set)
    if inter == 0:
        return 0.0

    # cosine-like normalization
    denom = math.sqrt(len(q_set) * len(c_set))
    return inter / denom if denom > 0 else 0.0


def retrieve_top_k(cases: List[Dict[str, Any]], query_text: str, k: int = 5) -> List[Tuple[float, Dict[str, Any]]]:
    scored: List[Tuple[float, Dict[str, Any]]] = []
    for c in cases:
        sim = compute_similarity(query_text, c)
        if sim > 0:
            scored.append((sim, c))
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:k]

def _format_cases_for_prompt(results: List[Tuple[float, Dict[str, Any]]]) -> str:
    lines = []
    for rank, (sim, case) in enumerate(results, start=1):
        lines.append(f"Case {rank}:")
        lines.append(f"- id: {case.get('id', '')}")
        lines.append(f"- category: {case.get('category', '')}")
        lines.append(f"- short_name: {case.get('short_name', '')}")
        lines.append(f"- similarity: {sim:.2f}")
        lines.append(f"- details: {case.get('details', '')}")
        lines.append("- actions:")
        for step in case.get("actions", []):
            lines.append(f"  * {step}")
        lines.append("")  
    return "\n".join(lines)

def llm_adapt_answer(query_text: str, results: List[Tuple[float, Dict[str, Any]]]) -> str:

    if not results:
        return (
            "I couldn’t find any similar cases in the current knowledge base. "
        )

    cases_text = _format_cases_for_prompt(results)

    system_prompt = (
        "You are an HPLC troubleshooting assistant in a pharmaceutical QC lab.\n"
        "You will be given:\n"
        "1) The user's free-text description of the chromatographic problem.\n"
        "2) A set of retrieved past cases with categories, details, and actions.\n\n"
        "Your job:\n"
        "- Synthesize a short explanation (2–4 sentences) of the most likely cause(s).\n"
        "- Then give a numbered list of 3–8 concrete troubleshooting steps.\n"
        "- Only use information that is consistent with the retrieved cases.\n"
        "- Be conservative and remind the user to confirm against instrument manual and SOPs.\n"
        "- Do NOT invent new exotic causes that are not hinted at in the cases.\n"
    )

    user_prompt = (
        f"User description of the problem:\n"
        f"\"{query_text}\"\n\n"
        f"Top retrieved cases:\n"
        f"{cases_text}\n\n"
        f"Now, write a concise troubleshooting recommendation tailored to the user."
    )

    # Call OpenAI chat completion
    completion = client.chat.completions.create(
        model="gpt-4.1-mini", 
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )

    return completion.choices[0].message.content.strip()
