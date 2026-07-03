import re
from dataclasses import dataclass


@dataclass
class HeaderInfo:
    candidate_name: str = ""
    designation: str = ""
    email: str = ""
    phone: str = ""
    linkedin: str = ""
    github: str = ""


class HeaderParser:

    DESIGNATION_KEYWORDS = [
        "software engineer",
        "senior software engineer",
        "lead software engineer",
        "software developer",
        "backend developer",
        "frontend developer",
        "full stack developer",
        "java developer",
        "python developer",
        "data engineer",
        "data scientist",
        "machine learning engineer",
        "ai engineer",
        "devops engineer",
        "cloud engineer",
        "technical lead",
        "engineering manager",
        "architect",
        "consultant",
        "analyst",
    ]

    EMAIL_PATTERN = re.compile(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    )

    PHONE_PATTERN = re.compile(
        r"(\+?\d[\d\-\(\)\s]{8,}\d)"
    )

    def parse(self, header_text: str) -> HeaderInfo:

        info = HeaderInfo()

        lines = [
            line.strip()
            for line in header_text.splitlines()
            if line.strip()
        ]

        info.email = self._extract_email(header_text)
        info.phone = self._extract_phone(header_text)
        info.linkedin = self._extract_linkedin(header_text)
        info.github = self._extract_github(header_text)

        info.candidate_name = self._extract_name(lines)
        info.designation = self._extract_designation(lines)

        return info

    def _extract_email(self, text: str) -> str:
        match = self.EMAIL_PATTERN.search(text)
        return match.group(0) if match else ""

    def _extract_phone(self, text: str) -> str:
        match = self.PHONE_PATTERN.search(text)
        return match.group(0).strip() if match else ""

    def _extract_linkedin(self, text: str) -> str:

        for line in text.splitlines():
            if "linkedin" in line.lower():
                return line.strip()

        return ""

    def _extract_github(self, text: str):

        for line in text.splitlines():
            if "github" in line.lower():
                return line.strip()

        return ""

    def _extract_name(self, lines):

        blocked = [
            "linkedin",
            "github",
            "@",
            "http",
            "www",
            "phone",
            "mobile",
            "contact",
            "summary",
            "experience",
            "education",
            "skills",
            "project",
            "certification",
            "objective",
        ]

        for line in lines:

            candidate = (
                line.replace('"', "")
                .replace("'", "")
                .strip()
            )

            lower = candidate.lower()

            if any(word in lower for word in blocked):
                continue

            if any(char.isdigit() for char in candidate):
                continue

            words = candidate.split()

            if len(words) < 2 or len(words) > 4:
                continue

            capitals = sum(
                word[0].isupper()
                for word in words
                if word
            )

            if capitals >= 2:
                return candidate.title()

        return ""

    def _extract_designation(self, lines):

        for line in lines:

            lower = line.lower()

            for keyword in self.DESIGNATION_KEYWORDS:

                if keyword in lower:
                    return line.strip()

        return ""