from src.validation import (
    clean_keywords,
    csv_safe_rows,
    safe_output_filename,
    validate_mappings,
)


def test_clean_keywords_dedupes_case_and_spacing_variants():
    assert clean_keywords(
        [" Indoor  Plants ", "indoor plants", "", None, 42, "buy indoor plants"]
    ) == ["Indoor Plants", "buy indoor plants"]


def test_validate_mappings_drops_invented_duplicate_and_bad_intent_rows():
    harvested = ["how to water indoor plants", "buy indoor plants", "indoor plants near me"]
    rows = validate_mappings(
        [
            {
                "Cluster": " Care ",
                "Intent": "informational",
                "Keyword": "HOW TO WATER INDOOR PLANTS",
                "Extra": "dropped",
            },
            {"Cluster": "Care", "Intent": "Informational", "Keyword": "how to water indoor plants"},
            {"Cluster": "Invented", "Intent": "Informational", "Keyword": "never harvested"},
            {"Cluster": "Buying", "Intent": "Commercial", "Keyword": "buy indoor plants"},
            {"Cluster": "", "Intent": "Navigational", "Keyword": "indoor plants near me"},
            "not a row",
        ],
        harvested,
    )
    assert rows == [
        {
            "Cluster": "Care",
            "Intent": "Informational",
            "Keyword": "how to water indoor plants",
        }
    ]


def test_validate_mappings_rejects_non_list_model_output():
    assert validate_mappings({"Cluster": "Care"}, ["indoor plants"]) == []
    assert validate_mappings(None, ["indoor plants"]) == []


def test_safe_output_filename_cannot_escape_the_folder():
    assert safe_output_filename("../../etc/passwd") == "etc_passwd_SEO_Plan.csv"
    assert safe_output_filename("Indoor Plants") == "Indoor_Plants_SEO_Plan.csv"
    assert safe_output_filename("///") == "keywords_SEO_Plan.csv"


def test_csv_safe_rows_prefixes_formula_cells():
    rows = csv_safe_rows(
        [{"Cluster": "=SUM(A1:A2)", "Intent": "Informational", "Keyword": "@indoor plants"}]
    )
    assert rows[0]["Cluster"] == "'=SUM(A1:A2)"
    assert rows[0]["Keyword"] == "'@indoor plants"
    assert rows[0]["Intent"] == "Informational"
