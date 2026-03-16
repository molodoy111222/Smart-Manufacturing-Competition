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
