from src.main import parse_natural_language, map_steps_to_ecute_test_blocks, convert_to_json, demo

def test_parse_natural_language():
    scenario = "Start engine\nCheck dashboard\nAccelerate to 60 km/h\nBrake to a stop"
    expected = ["Start engine", "Check dashboard", "Accelerate to 60 km/h", "Brake to a stop"]
    assert parse_natural_language(scenario) == expected

def test_map_steps_to_ecute_test_blocks():
    steps = ["Start engine", "Check dashboard", "Accelerate to 60 km/h", "Brake to a stop"]
    expected = [
        {"step": "Start engine", "action": "Start engine"},
        {"step": "Check dashboard", "action": "Check dashboard"},
        {"step": "Accelerate to 60 km/h", "action": "Accelerate to 60 km/h"},
        {"step": "Brake to a stop", "action": "Brake to a stop"}
    ]
    assert map_steps_to_ecute_test_blocks(steps) == expected

def test_convert_to_json():
    test_blocks = [
        {"step": "Start engine", "action": "Start engine"},
        {"step": "Check dashboard", "action": "Check dashboard"},
        {"step": "Accelerate to 60 km/h", "action": "Accelerate to 60 km/h"},
        {"step": "Brake to a stop", "action": "Brake to a stop"}
    ]
    expected = {
        "test_sequence": [
            {"step": "Start engine", "action": "Start engine"},
            {"step": "Check dashboard", "action": "Check dashboard"},
            {"step": "Accelerate to 60 km/h", "action": "Accelerate to 60 km/h"},
            {"step": "Brake to a stop", "action": "Brake to a stop"}
        ]
    }
    assert convert_to_json(test_blocks) == expected

def test_demo():
    expected = {
        "test_sequence": [
            {"step": "Start engine", "action": "Start engine"},
            {"step": "Check dashboard", "action": "Check dashboard"},
            {"step": "Accelerate to 60 km/h", "action": "Accelerate to 60 km/h"},
            {"step": "Brake to a stop", "action": "Brake to a stop"}
        ]
    }
    assert demo() == expected
