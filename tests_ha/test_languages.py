"""Language lookup of the integration's own texts (#119)."""

import re

import pytest

from custom_components.smart_shutter_control.calibration_flow import TABLE_LABELS
from custom_components.smart_shutter_control.const import LANGUAGES, TEXT_LANGUAGES, language_key
from custom_components.smart_shutter_control.flow_common import BASE_WORDS


@pytest.mark.parametrize(
    ("language", "key"),
    [
        ("de", "de"),
        ("de-CH", "de"),
        ("pt-BR", "pt"),
        ("zh-Hans", "zh-Hans"),
        ("zh-hans", "zh-Hans"),
        ("zh-Hant", "zh-Hans"),
        ("zh", "zh-Hans"),
        ("ja", "ja"),
        ("th", "th"),
        ("sv", "en"),
        (None, "en"),
        ("", "en"),
    ],
)
def test_language_key(language, key):
    assert language_key(language) == key


@pytest.mark.parametrize("table", [BASE_WORDS, TABLE_LABELS], ids=["base_words", "table_labels"])
def test_every_language_has_its_words(table):
    for language in TEXT_LANGUAGES:
        assert language in table, language
        assert table[language].keys() == table["en"].keys(), language


def test_language_options_are_valid_translation_keys():
    """hassfest allows only [a-z0-9-_] in a selector option key."""
    assert all(re.fullmatch(r"[a-z0-9][a-z0-9-_]*[a-z0-9]", option) for option in LANGUAGES)
    assert sorted(language_key(option) for option in LANGUAGES[1:]) == sorted(TEXT_LANGUAGES)
