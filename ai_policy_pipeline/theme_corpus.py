"""
theme_corpus.py
================
Paraphrased (not quoted) notes on how each organisation frames each AI-policy
theme, drawn from reading their published material — company AI-principles
pages, government frameworks, NIST/OECD/EU documents, and a peer-reviewed
comparative survey (Baker & Xiang, 2023, arXiv:2312.01555). This is the
qualitative layer behind the presence/absence matrix in data/policy_themes.csv:
it captures *what each org means*, not just whether they mention a theme.

Edit freely — add new orgs/phrases as you read more sources, or replace
entirely with your own research notes (e.g. Essex CC / UK LA peers).
"""

THEME_CORPUS = {
    "Transparency": {
        "Google": "vague framing relevant explanations appropriate transparency control over data use",
        "Microsoft": "transparency notes document capabilities limitations building block technology understandable behaviour",
        "Meta": "transparency about how data is used and shared with users",
        "Amazon": "transparent enough that users can decide whether or how to use a model",
        "IBM": "model behaviour understandable to users developers notice of data use",
        "Samsung": "transparency limited where it would compromise corporate competitiveness trade secrets",
        "OpenAI": "public model spec safety evaluations hub open publishing of test results living document",
        "Anthropic": "transparency hub recurring public risk reports balanced against sensitive security detail redaction",
        "OECD": "transparency and explainability paired principle disclosure obligations for AI actors traceability",
        "NIST": "transparency tied to documentation traceability across the AI lifecycle privacy overlap",
        "EU": "technical documentation disclosure obligations mandatory for high risk systems conformity",
        "UK": "explainability so end users understand automated decisions made about them",
        "Japan": "transparency guidance for AI actors across the development lifecycle",
        "Academia": "explainability as foundation for transparency understandable to users developers stakeholders",
    },
    "Accountability": {
        "Google": "accountable to people explanations feedback opportunities for appeal",
        "Microsoft": "people who design build deploy systems are accountable not the system itself",
        "Meta": "internal self governance measures user appeal processes",
        "Amazon": "governance named as important limited implementation detail provided",
        "IBM": "discussed extensively but not one of the headline primary principles",
        "Samsung": "accountability and governance omitted from published framework entirely",
        "OpenAI": "model spec as reference point for feedback critique tracking behaviour changes over time",
        "Anthropic": "responsible scaling officer role whistleblowing channels anti retaliation protections escalation",
        "OECD": "accountability elevated to standalone principle folding in traceability risk management",
        "NIST": "accountability paired with transparency as joint governance function",
        "EU": "legal liability conformity assessment obligations for providers and deployers",
        "UK": "holding the AI system itself accountable not only its operators",
        "Saudi Arabia": "accountability of both people across supply chain and the system itself",
    },
    "Fairness / Bias": {
        "Google": "avoid creating or reinforcing unfair bias framed narrowly",
        "Microsoft": "equal treatment across groups named directly as core principle",
        "Amazon": "auditing training data and outcomes named directly",
        "IBM": "bias detection tooling fairness named directly",
        "Meta": "fairness named directly as core principle",
        "Samsung": "fairness folded into diversity and inclusion rather than named separately",
        "OpenAI": "rigorously evaluating content to avoid reinforcing biases or stereotypes",
        "Government bodies": "non discrimination unanimous explicit commitment across all regions reviewed",
        "Academia": "bias mitigation disparity metrics protected groups fairness debugging",
    },
    "Privacy / Data protection": {
        "Meta": "assessing privacy risk in collection use sharing of information",
        "Google": "consent and notice for how data is used or shared",
        "IBM": "at least notice given to users about data use",
        "Microsoft": "preventing data breaches security oriented framing of privacy",
        "Amazon": "preventing data breaches security oriented framing of privacy",
        "Samsung": "preventing data breaches security oriented framing of privacy",
        "NIST": "privacy enhancing terminology overlap with security bias transparency risk",
        "UK": "data protection and security treated together as one requirement",
        "Anthropic": "access management compartmentalization insider risk program clearance levels",
        "EU": "GDPR alignment lawful basis data minimisation purpose limitation",
    },
    "Safety": {
        "Google": "built and tested for safety avoiding unintended harmful results",
        "Microsoft": "safety grouped together with reliability rather than standalone",
        "Meta": "safety grouped together with robustness rather than standalone",
        "Samsung": "safety not explicitly named limiting harm to humans and environment discussed",
        "IBM": "safety omitted from published principle set entirely",
        "Amazon": "safety omitted from published principle set entirely",
        "OECD": "robustness security and safety bundled into one combined principle",
        "NIST": "safety named as a distinct explicit attribute of trustworthy AI",
        "Anthropic": "graded capability thresholds catastrophic risk safeguards chemical biological cyber autonomous",
        "OpenAI": "three part safety strategy educate evaluate collaborate proactive protocols audits",
        "Australia": "do no harm principle minimise harm and negative outcomes",
    },
    "Robustness / Reliability": {
        "Meta": "robustness named directly as core principle",
        "IBM": "robustness named directly as core principle",
        "Amazon": "robustness named directly as core principle",
        "Microsoft": "reliability terminology used instead of robustness",
        "Google": "robustness not discussed directly related safety avoid unintended results",
        "Samsung": "robustness reliability accuracy not discussed in framework at all",
        "Anthropic": "red teaming security compartmentalization external expert review of risk reports",
        "Government bodies": "resilience against attacks recover from failure without causing harm",
        "Academia": "adversarial robustness quantified metrics counterfactual explanation based robustness score",
    },
}
