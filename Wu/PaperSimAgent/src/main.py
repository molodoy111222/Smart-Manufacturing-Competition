import argparse

from src.pipeline import run_pipeline


DEFAULT_PAPER_PATH = "data/input_papers/sample_paper.txt"


def main():
    parser = argparse.ArgumentParser(description="PaperSimAgent pipeline runner")
    parser.add_argument(
        "--paper",
        type=str,
        default=DEFAULT_PAPER_PATH,
        help=f"Path to the input paper file (.txt or .pdf). Default: {DEFAULT_PAPER_PATH}",
    )
    args = parser.parse_args()

    print("Using paper:", args.paper)
    result = run_pipeline(args.paper)

    print("Pipeline finished.")
    print("Spec path:", result.get("spec_path"))
    print("Generated project dir:", result.get("project_dir"))
    print("Run status:", result.get("run_status"))

    check = result.get("check_result", {})
    print("Run command:", check.get("command"))
    print("Has outputs:", check.get("has_outputs"))
    print("Output files:", check.get("output_files"))
    print("STDOUT preview:")
    print(check.get("stdout_preview"))
    print("STDERR preview:")
    print(check.get("stderr_preview"))


if __name__ == "__main__":
    main()
