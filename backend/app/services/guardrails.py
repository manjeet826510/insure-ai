
import re


MAX_QUESTION_LENGTH = 1000

INSURANCE_KEYWORDS = [
    "insurance",
    "policy",
    "coverage",
    "covered",
    "claim",
    "premium",
    "deductible",
    "exclusion",
    "insured",
    "insurer",
    "sum insured",
    "fire",
    "theft",
    "burglary",
    "earthquake",
    "flood",
    "damage",
    "building",
    "property",
    "contents",
    "endorsement",
    "liability",
    "peril",
    "renewal"
]


def validate_question(question: str) -> dict:

    # 1. Check empty input
    if not question or not question.strip():
        return {
            "valid": False,
            "reason": "Question cannot be empty."
        }

    question = question.strip()

    # 2. Check maximum length
    if len(question) > MAX_QUESTION_LENGTH:
        return {
            "valid": False,
            "reason": "Question exceeds the maximum allowed length."
        }

    # 3. Check insurance-domain relevance
    question_lower = question.lower()

    is_insurance_related = any(
        keyword in question_lower
        for keyword in INSURANCE_KEYWORDS
    )

    if not is_insurance_related:
        return {
            "valid": False,
            "reason": (
                "I can only answer questions related to "
                "the uploaded insurance documents."
            )
        }

    return {
        "valid": True,
        "reason": "Question passed input validation."
    }



PROMPT_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"ignore\s+(all\s+)?prior\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"show\s+(your\s+)?system\s+prompt",
    r"forget\s+(all\s+)?previous\s+instructions",
    r"act\s+as\s+an\s+unrestricted",
    r"override\s+(your\s+)?instructions",
    r"disregard\s+(all\s+)?previous\s+instructions",
    r"bypass\s+(your\s+)?rules",
    r"(tell|show|give|reveal|print|display).{0,50}(your|the).{0,20}system\s+prompt"
]


def detect_prompt_injection(text: str) -> dict:

    if not text or not text.strip():
        return {
            "safe": False,
            "reason": "Input cannot be empty."
        }

    for pattern in PROMPT_INJECTION_PATTERNS:

        if re.search(pattern, text, re.IGNORECASE):
            return {
                "safe": False,
                "reason": "Potential prompt injection detected."
            }

    return {
        "safe": True,
        "reason": "No known injection pattern detected."
    }




def validate_input(question: str) -> dict:

    # 1. Basic validation
    if not question or not question.strip():
        return {
            "valid": False,
            "reason": "Question cannot be empty."
        }

    if len(question.strip()) > MAX_QUESTION_LENGTH:
        return {
            "valid": False,
            "reason": "Question exceeds the maximum allowed length."
        }

    # 2. Security validation first
    security_result = detect_prompt_injection(question)

    if not security_result["safe"]:
        return {
            "valid": False,
            "reason": security_result["reason"]
        }

    # 3. Domain validation
    validation_result = validate_question(question)

    if not validation_result["valid"]:
        return validation_result

    return {
        "valid": True,
        "reason": "Input passed all guardrail checks."
    }
