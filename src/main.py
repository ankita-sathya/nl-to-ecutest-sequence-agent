import json

def parse_natural_language(scenario: str) -> list:
    """Parse natural language scenario into a list of steps."""
    return scenario.split('\n')

def map_steps_to_ecute_test_blocks(steps: list) -> list:
    """Map parsed steps to ECUTE test block format."""
    return [{'step': step, 'action': step} for step in steps]

def convert_to_json(test_blocks: list) -> dict:
    """Convert test blocks to a JSON-serializable dictionary."""
    return {'test_sequence': test_blocks}

def demo() -> dict:
    """Run the conversion on a sample scenario."""
    scenario = "Start engine\nCheck dashboard\nAccelerate to 60 km/h\nBrake to a stop"
    steps = parse_natural_language(scenario)
    test_blocks = map_steps_to_ecute_test_blocks(steps)
    return convert_to_json(test_blocks)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
