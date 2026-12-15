"""The curated, versioned rule set covering the documented CMP scenarios."""

from dataclasses import replace

from app.domain.decision_models import Check, Condition, Duty, Rule, RulePack
from app.domain.knowledge import KNOWLEDGE_VERSION, RAG_KNOWLEDGE_VERSION, SectionKey
from app.domain.spdx_catalog import SPDX_LIST_VERSION

MIT = "MIT"
APACHE = "Apache-2.0"
GPL2 = "GPL-2.0-only"
GPL3 = "GPL-3.0-only"
MPL = "MPL-2.0"
AGPL = "AGPL-3.0-only"
PROPRIETARY = "LicenseRef-Proprietary"
LINUX_NOTE = "Linux-syscall-note"

DOC_VERSIONS = {
    MIT: "unversioned-v3.29.0", APACHE: "2.0", GPL2: "2.0", GPL3: "3.0", MPL: "2.0",
    AGPL: "3.0", "LGPL-2.1-only": "2.1", "LGPL-3.0-only": "3.0", LINUX_NOTE: "unversioned-v3.29.0",
}


def ref(spdx_id: str, key: str) -> SectionKey:
    return SectionKey(spdx_id, DOC_VERSIONS[spdx_id], key)


def all_of(*terms: Check | Condition) -> Condition:
    return Condition("ALL", terms)


COMBINED = Check("integration", "COMBINED")
INDEPENDENT = Check("integration", "INDEPENDENT")
DISTRIBUTED = Check("distribution", "DISTRIBUTED", "CONTAINS")
DISTRIBUTION_FORM = Condition("ANY", (Check("distribution_form", "SOURCE"), Check("distribution_form", "BINARY")))
BINARY = Check("distribution_form", "BINARY")
NETWORK = Check("distribution", "NETWORK_ACCESS", "CONTAINS")
NO_CONVEYANCE = Condition("NOT", (DISTRIBUTED,))
NO_SEPARATE_PERMISSION = Check("separate_permission", False)

MIT_NOTICE = ref(MIT, "permission-notice")
GPL3_SOURCE = ref(GPL3, "5")
GPL3_BINARY = ref(GPL3, "6")
APACHE_TERMS = ref(APACHE, "4")
APACHE_NOTICE = ref(APACHE, "4d")
MPL_SOURCE = ref(MPL, "3.1")
MPL_BINARY = ref(MPL, "3.2")
MPL_LARGER = ref(MPL, "3.3")
MPL_SECONDARY = ref(MPL, "1.5")
MPL_EXHIBIT_B = ref(MPL, "exhibit-b")
AGPL_REMOTE = ref(AGPL, "13")
GPL3_DUTIES = (Duty("KEEP_GPL_TERMS", GPL3_SOURCE), Duty("PROVIDE_GPL_SOURCE", GPL3_BINARY, BINARY))


def _lgpl_rules(source: str, modern: bool) -> tuple[Rule, ...]:
    base = ref(source, "4" if modern else "6")
    static = ref(source, "4d0" if modern else "6a")
    shared = ref(source, "4d1" if modern else "6b")
    common = (COMBINED, DISTRIBUTED, BINARY, Check("proprietary_target", True),
              Check("library_scope_verified", True))
    rules = []
    for route, clause, action in (
        ("STATIC_MATERIAL", static, "PROVIDE_RELINK_MATERIAL"),
        ("SHARED_LIBRARY", shared, "PRESERVE_REPLACEABLE_LIBRARY"),
    ):
        sections = (base, clause)
        duties = (Duty("KEEP_LGPL_NOTICES", base), Duty(action, clause))
        if modern:
            installation = ref(source, "4e")
            sections += (installation, GPL3_BINARY)
            duties += (Duty("PROVIDE_INSTALLATION_INFORMATION", installation, Check("installation_info_required", True)),)
        suffix = ("3" if modern else "21") + ("S" if route == "STATIC_MATERIAL" else "D")
        rules.append(Rule(
            f"CMP-008-{suffix}", source, PROPRIETARY,
            all_of(*common, Check("relink_route", route), Check("relink_path_available", True),
                   Check("reverse_engineering_allowed", True)),
            "CONDITIONAL", "Kütüphane ve uygulama için doğrulanan yeniden bağlama yolu korunmalı.",
            sections, duties,
        ))
    rules.append(Rule(
        f"CMP-008-{'3' if modern else '21'}-BLOCKED", source, PROPRIETARY,
        all_of(*common, Check("relink_path_available", False), Check("other_relink_path_excluded", True)),
        "INCOMPATIBLE", "Doğrulanan dağıtımda yeniden bağlama yolları karşılanamıyor.", (base, static, shared),
    ))
    return tuple(rules)


RULES = RulePack(
    "compatibility-1.0.0", KNOWLEDGE_VERSION, SPDX_LIST_VERSION,
    (
        Rule("CMP-001", MIT, GPL3, all_of(COMBINED, DISTRIBUTED, DISTRIBUTION_FORM),
             "CONDITIONAL", "MIT bildirimi ile birleşik çalışmanın GPLv3 dağıtım şartları birlikte korunmalı.",
             (MIT_NOTICE, GPL3_SOURCE, GPL3_BINARY), (Duty("KEEP_MIT_NOTICE", MIT_NOTICE), *GPL3_DUTIES)),
        Rule("CMP-002", MIT, APACHE, all_of(COMBINED, DISTRIBUTED, Check("contribution_authorized", True)),
             "CONDITIONAL", "MIT bildirimi ve yetkili katkının Apache dağıtım şartları korunmalı.",
             (MIT_NOTICE, ref(APACHE, "2"), APACHE_TERMS),
             (Duty("KEEP_MIT_NOTICE", MIT_NOTICE), Duty("KEEP_APACHE_TERMS", APACHE_TERMS))),
        Rule("CMP-003", APACHE, GPL3, all_of(COMBINED, DISTRIBUTED, DISTRIBUTION_FORM),
             "CONDITIONAL", "Apache bildirimleri, geçerliyse NOTICE atıfları ve GPLv3 dağıtım yolu korunmalı.",
             (ref(APACHE, "3"), APACHE_TERMS, APACHE_NOTICE, GPL3_SOURCE, GPL3_BINARY, ref(GPL3, "11")),
             (Duty("KEEP_APACHE_TERMS", APACHE_TERMS), Duty("KEEP_APACHE_NOTICE", APACHE_NOTICE, Check("apache_notice", True)), *GPL3_DUTIES),
             guidance=("https://www.apache.org/licenses/GPL-compatibility.html",)),
        Rule("CMP-004", APACHE, GPL2, all_of(COMBINED, DISTRIBUTED, NO_SEPARATE_PERMISSION),
             "INCOMPATIBLE", "Apache patent ve ek şartları istenen birleşik GPLv2-only yolu ile bağdaşmıyor.",
             (ref(APACHE, "3"), ref(APACHE, "9"), ref(GPL2, "6"), ref(GPL2, "7")),
             guidance=("https://www.apache.org/licenses/GPL-compatibility.html",)),
        Rule("CMP-005", GPL2, GPL3, all_of(COMBINED, DISTRIBUTED, NO_SEPARATE_PERMISSION),
             "INCOMPATIBLE", "Yalnız GPLv2 bildirimi doğrulanan kapsamda GPLv3 seçimi vermiyor.",
             (ref(GPL2, "2"), ref(GPL2, "9"), GPL3_SOURCE, ref(GPL3, "14"))),
        Rule("CMP-006", "GPL-2.0-or-later", GPL3,
             all_of(COMBINED, DISTRIBUTED, DISTRIBUTION_FORM, Check("all_v3_eligible", True)),
             "CONDITIONAL", "Doğrulanan or-later bildirimi üzerinden GPLv3 seçildi.",
             (ref(GPL2, "9"), GPL3_SOURCE, GPL3_BINARY, ref(GPL3, "14")), GPL3_DUTIES,
             selected_version=GPL3),
        Rule("CMP-007", GPL3, MIT, all_of(COMBINED, DISTRIBUTED, NO_SEPARATE_PERMISSION),
             "INCOMPATIBLE", "Kapsanan bütün çalışma yalnız MIT koşullarıyla verilemez.",
             (GPL3_SOURCE, ref(GPL3, "4"), MIT_NOTICE)),
        *_lgpl_rules("LGPL-2.1-only", False),
        *_lgpl_rules("LGPL-3.0-only", True),
        Rule("CMP-009", MPL, PROPRIETARY,
             all_of(DISTRIBUTED, DISTRIBUTION_FORM, Check("integration", "COMBINED"),
                    Check("mpl_larger_work", True), Check("separate_files_verified", True), Check("proprietary_target", True)),
             "CONDITIONAL", "Ayrı dosya kapsamı korunur ve kapsanan kaynak MPL koşullarıyla sunulur.",
             (ref(MPL, "1.7"), MPL_SOURCE, MPL_BINARY, MPL_LARGER),
             (Duty("KEEP_MPL_SOURCE", MPL_SOURCE), Duty("PROVIDE_MPL_SOURCE_ACCESS", MPL_BINARY, BINARY))),
        Rule("CMP-010", MPL, GPL3,
             all_of(COMBINED, DISTRIBUTED, Check("mpl_larger_work", True), Check("mpl_exhibit_b", False), Check("mpl_legacy_only", False)),
             "CONDITIONAL", "Doğrulanan ikincil lisans yolunda alıcının MPL veya GPLv3 seçeneği korunmalı.",
             (MPL_SECONDARY, MPL_LARGER, MPL_EXHIBIT_B, MPL_SOURCE, GPL3_SOURCE),
             (Duty("KEEP_MPL_SOURCE", MPL_SOURCE), Duty("PRESERVE_MPL_RECIPIENT_CHOICE", MPL_LARGER))),
        Rule("CMP-010-BLOCKED", MPL, GPL3,
             all_of(COMBINED, DISTRIBUTED, Check("mpl_larger_work", True),
                    Condition("ANY", (Check("mpl_exhibit_b", True), Check("mpl_legacy_only", True)))),
             "INCOMPATIBLE", "Doğrulanan §1.5 olgusu ikincil lisans yolunu kapatıyor.",
             (MPL_SECONDARY, MPL_LARGER, MPL_EXHIBIT_B)),
        Rule("CMP-011", AGPL, AGPL,
             all_of(NETWORK, NO_CONVEYANCE, Check("modified", True), Check("network_interaction", True)),
             "CONDITIONAL", "Değiştirilmiş sürümle uzaktan etkileşen kullanıcılara kaynak edinme olanağı sunulmalı.",
             (AGPL_REMOTE,), (Duty("OFFER_AGPL_NETWORK_SOURCE", AGPL_REMOTE),)),
        Rule("CMP-011-UNMODIFIED", AGPL, AGPL,
             all_of(NETWORK, NO_CONVEYANCE, Check("modified", False), Check("network_interaction", True)),
             "COMPATIBLE", "Doğrulanan değişikliksiz ağ senaryosu §13 kaynak sunma tetikleyicisini karşılamıyor.",
             (AGPL_REMOTE, ref(AGPL, "2"))),
        Rule("CMP-012", MIT, GPL3,
             all_of(INDEPENDENT, DISTRIBUTED, Check("distribution_form", "SOURCE"), Check("package_scope_verified", True)),
             "COMPATIBLE", "Ayrı kaynak paketleri kendi bildirim ve dağıtım şartlarını korur.",
             (MIT_NOTICE, ref(GPL3, "4"), GPL3_SOURCE),
             (Duty("KEEP_MIT_NOTICE", MIT_NOTICE), Duty("KEEP_GPL_NOTICES", ref(GPL3, "4")))),
        Rule("RULE-LINUX-SYSCALL", GPL2, PROPRIETARY,
             all_of(INDEPENDENT, Check("distribution", "INTERNAL", "CONTAINS"),
                    Check("proprietary_target", True), Check("syscall_scope_verified", True)),
             "COMPATIBLE", "Doğrulanan Linux istisnası ve normal sistem çağrısı kapsamı ayrı kullanım yolunu destekliyor.",
             (ref(LINUX_NOTE, "note"), ref(GPL2, "6")), source_exception=LINUX_NOTE),
    ),
)

# Both source and binary paths are documented for these two combinations.
# An omitted form leaves the binary source duty pending for review.
RAG_RULES = replace(
    RULES, rule_set_version="compatibility-1.0.1", knowledge_version=RAG_KNOWLEDGE_VERSION,
    rules=tuple(
        replace(rule, revision=2, condition=all_of(COMBINED, DISTRIBUTED))
        if rule.rule_id in {"CMP-001", "CMP-003"} else rule
        for rule in RULES.rules
    ),
)
