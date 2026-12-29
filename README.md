Last updated: 2026-12-08

# مكتبة docker_slsa للغة APL

مكتبة docker_slsa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docker_slsa`.

## التثبيت

```
عمار مكتبة تحميل docker_slsa
```

أو من داخل مشروعك:

```apl
استورد docker_slsa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docker_slsa`، فلازم تكون متسطبة:

```
pip install docker-slsa
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 10، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكير_سلسا_سلسا_بويلد_افتراضي_بوليسي` | `docker_slsa.slsa.build_default_policy` | دالة |
| `دوكير_سلسا_سلسا_فيريفيكاتيون_نتيجة` | `docker_slsa.slsa.VerificationResult` | دالة |
| `دوكير_سلسا_سلسا_كونتينير_SLSA_فيريفير` | `docker_slsa.slsa.ContainerSLSAVerifier` | دالة |
| `دوكير_سلسا_سلسا_كونتينير_SLSA_فيريفير_فيريفي` | `docker_slsa.slsa.ContainerSLSAVerifier.verify` | دالة |
| `دوكير_سلسا_فيريفير_بروفينانك_فيريفيكاتيون_نتيجة` | `docker_slsa.verifier.ProvenanceVerificationResult` | دالة |
| `دوكير_سلسا_فيريفير_دوكير_كومبوس_بروفينانك_فيريفير` | `docker_slsa.verifier.DockerComposeProvenanceVerifier` | دالة |
| `دوكير_سلسا_فيريفير_دوكير_كومبوس_بروفينانك_فيريفير_فيريفي` | `docker_slsa.verifier.DockerComposeProvenanceVerifier.verify` | دالة |
| `دوكير_سلسا_فيريفير_سيرفيك_فيريفيكاتيون_نتيجة` | `docker_slsa.verifier.ServiceVerificationResult` | دالة |
| `دوكير_سلسا_فيريفير_فيريفي_دوكير_كومبوس_بروفينانك` | `docker_slsa.verifier.verify_docker_compose_provenance` | دالة |
| `دوكير_سلسا_يرورس_بروفينانك_فيريفيكاتيون_خطأ` | `docker_slsa.errors.ProvenanceVerificationError` | دالة |
| `دوكير_سلسا_سلسا_SLSA_جينيراتور_يدينتيتي_باتيرن` | `docker_slsa.slsa.SLSA_GENERATOR_IDENTITY_PATTERN` | ثابت |
| `دوكير_سلسا_سلسا_جيثوب_OIDC_يسوير` | `docker_slsa.slsa.GITHUB_OIDC_ISSUER` | ثابت |
