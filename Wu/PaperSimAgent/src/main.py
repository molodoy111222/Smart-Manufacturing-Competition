from src.pipeline import run_pipeline


def main():
    pdf_path = "data/input_papers/sample_paper.txt"
    result = run_pipeline(pdf_path)

    print("Pipeline finished.")
    print("Spec path:", result.get("spec_path"))
    print("Generated project dir:", result.get("project_dir"))
    print("Run status:", result.get("run_status"))


if __name__ == "__main__":
    main()
from src.pipeline import run_pipeline


def main():
    pdf_path = "data/input_papers/sample_paper.txt"
    result = run_pipeline(pdf_path)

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