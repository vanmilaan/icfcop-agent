def mock_claude(prompt: str) -> dict:
    return {
        "condition": "Twee van de vijf accounts hadden toegangsrechten die niet zijn herzien",
        "criterion": "Toegangsrechten worden jaarlijks gereviewed conform ISO 27001 A.5.18",
        "cause": "Het review-proces was niet ingepland voor Q4",
        "effect": "Risico op ongeautoriseerde toegang tot kritieke systemen",
        "cross_framework_impact": [
            {"framework": "ISO 27001", "control_id": "A.5.18", "status": "gap"},
            {"framework": "DORA",      "control_id": "Art. 9",  "status": "gap"},
            {"framework": "SOC 2",     "control_id": "CC6.2",   "status": "gap"},
        ],
    }
