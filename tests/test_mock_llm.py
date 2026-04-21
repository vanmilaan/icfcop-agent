import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agent"))

from mock_llm import mock_claude

def test_mock_claude_geeft_dict_terug():
    resultaat = mock_claude("een willekeurige prompt")
    assert isinstance(resultaat, dict), "Verwacht een dict"

def test_mock_claude_heeft_verplichte_sleutels():
    resultaat = mock_claude("een willekeurige prompt")
    for sleutel in ["condition", "criterion", "cause", "effect", "cross_framework_impact"]:
        assert sleutel in resultaat, f"Sleutel ontbreekt: {sleutel}"

def test_mock_claude_heeft_drie_frameworks():
    resultaat = mock_claude("een willekeurige prompt")
    assert len(resultaat["cross_framework_impact"]) == 3, "Verwacht drie framework-impacts"

test_mock_claude_geeft_dict_terug()
test_mock_claude_heeft_verplichte_sleutels()
test_mock_claude_heeft_drie_frameworks()
print("Alle tests geslaagd.")
