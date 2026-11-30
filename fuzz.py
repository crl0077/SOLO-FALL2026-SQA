
import random
import string
import tempfile
from pathlib import Path
import parser

random.seed(42)

ITERATIONS = 100
failures = []
total_tests = 0


def random_string():
    return ''.join(
        random.choices(
            string.ascii_letters + string.digits + string.punctuation,
            k=random.randint(0, 50)
        )
    )


def random_value(depth=0):
    values = [None, True, False, random.randint(-1000, 1000),
              random_string()]

    if depth < 3:
        values.append([random_value(depth + 1) for _ in range(3)])
        values.append({
            random_string(): random_value(depth + 1)
            for _ in range(3)
        })

    return random.choice(values)


def fuzz_test(name, function, arguments):
    global total_tests
    total_tests += 1

    try:
        function(*arguments)
    except Exception as error:
        failures.append((name, repr(arguments), repr(error)))


with tempfile.TemporaryDirectory() as directory:
    yaml_file = Path(directory) / "fuzz_input.yaml"

    for i in range(ITERATIONS):

        data = {
            "name": random_value(),
            "spec": random_value(),
            "metadata": random_value()
        }

        fuzz_test(
            "checkIfWeirdYAML",
            parser.checkIfWeirdYAML,
            (random_string(),)
        )

        fuzz_test(
            "keyMiner",
            parser.keyMiner,
            (data, random_value())
        )

        fuzz_test(
            "getKeyRecursively",
            parser.getKeyRecursively,
            (data, [])
        )

        fuzz_test(
            "getValuesRecursively",
            lambda value: list(parser.getValuesRecursively(value)),
            (data,)
        )

        fuzz_test(
            "getValsFromKey",
            parser.getValsFromKey,
            (data, random.choice(list(data)), [])
        )

        fuzz_test(
            "checkIfValidHelm",
            parser.checkIfValidHelm,
            (random_string(),)
        )

        parser.key_jsonpath_mapping.clear()

        fuzz_test(
            "find_json_path_keys",
            parser.find_json_path_keys,
            (data,)
        )

        fuzz_test(
            "update_json_paths",
            parser.update_json_paths,
            ([random_string() for _ in range(5)],)
        )

        fuzz_test(
            "getSingleDict4MultiDocs",
            parser.getSingleDict4MultiDocs,
            (random.choice([[data], [data, data], [[]], [None]]),)
        )

        yaml_file.write_text(random_string(), encoding="utf-8")

        fuzz_test(
            "checkParseError",
            parser.checkParseError,
            (str(yaml_file),)
        )


print("\nFUZZ TESTING RESULTS")
print("--------------------")
print("Functions tested: 10")
print("Iterations per function:", ITERATIONS)
print("Total tests:", total_tests)
print("Unexpected exceptions:", len(failures))

for name, arguments, error in failures:
    print("\nFunction:", name)
    print("Input:", arguments)
    print("Error:", error)

print("\nFuzz testing completed.")
