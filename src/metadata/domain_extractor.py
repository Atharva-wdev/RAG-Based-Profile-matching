from knowledge.domains import PROJECT_DOMAINS


class DomainExtractor:

    def extract(self, text: str) -> list[str]:

        if not text:
            return []

        lower = text.lower()

        domains = []

        for domain, keywords in PROJECT_DOMAINS.items():

            for keyword in keywords:

                if keyword.lower() in lower:

                    domains.append(domain)

                    break

        return sorted(set(domains))