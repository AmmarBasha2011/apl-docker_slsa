"""مولّد تلقائياً — مكتبة docker_slsa لـ APL.

مكتبة docker_slsa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docker_slsa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCKER_SLSA_FUNCS = {
    "دوكير_سلسا_سلسا_بويلد_افتراضي_بوليسي": "docker_slsa.slsa.build_default_policy",
    "دوكير_سلسا_سلسا_فيريفيكاتيون_نتيجة": "docker_slsa.slsa.VerificationResult",
    "دوكير_سلسا_سلسا_كونتينير_SLSA_فيريفير": "docker_slsa.slsa.ContainerSLSAVerifier",
    "دوكير_سلسا_سلسا_كونتينير_SLSA_فيريفير_فيريفي": "docker_slsa.slsa.ContainerSLSAVerifier.verify",
    "دوكير_سلسا_فيريفير_بروفينانك_فيريفيكاتيون_نتيجة": "docker_slsa.verifier.ProvenanceVerificationResult",
    "دوكير_سلسا_فيريفير_دوكير_كومبوس_بروفينانك_فيريفير": "docker_slsa.verifier.DockerComposeProvenanceVerifier",
    "دوكير_سلسا_فيريفير_دوكير_كومبوس_بروفينانك_فيريفير_فيريفي": "docker_slsa.verifier.DockerComposeProvenanceVerifier.verify",
    "دوكير_سلسا_فيريفير_سيرفيك_فيريفيكاتيون_نتيجة": "docker_slsa.verifier.ServiceVerificationResult",
    "دوكير_سلسا_فيريفير_فيريفي_دوكير_كومبوس_بروفينانك": "docker_slsa.verifier.verify_docker_compose_provenance",
    "دوكير_سلسا_يرورس_بروفينانك_فيريفيكاتيون_خطأ": "docker_slsa.errors.ProvenanceVerificationError",
}

DOCKER_SLSA_CONSTS = {
    "دوكير_سلسا_سلسا_SLSA_جينيراتور_يدينتيتي_باتيرن": "docker_slsa.slsa.SLSA_GENERATOR_IDENTITY_PATTERN",
    "دوكير_سلسا_سلسا_جيثوب_OIDC_يسوير": "docker_slsa.slsa.GITHUB_OIDC_ISSUER",
}

IMPORT_MODULES = ['docker_slsa', 'docker_slsa.errors', 'docker_slsa.slsa', 'docker_slsa.verifier']
IMPORT_CHECK = r"(?<![\w.])(?:docker_slsa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCKER_SLSA_HELP = [
    "# docker_slsa - مكتبة docker_slsa للغة APL",
]

_DOCKER_SLSA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docker_slsa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCKER_SLSA_CONSTS:
        return DOCKER_SLSA_CONSTS[word]
    if word in DOCKER_SLSA_FUNCS:
        return DOCKER_SLSA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCKER_SLSA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCKER_SLSA_TOKEN.sub(_docker_slsa_replace, text)
