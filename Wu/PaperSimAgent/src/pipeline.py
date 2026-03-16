from src.paper.pdf_reader import extract_pdf_text
from src.paper.experiment_locator import locate_experiment_text
from src.extractors.simulation_spec_extractor import extract_simulation_spec
from src.generators.code_generator import generate_code_project


def run_pipeline(pdf_path: str) -> dict:
    # 1. 读取 PDF 文本
    full_text = extract_pdf_text(pdf_path)

    # 2. 找到实验/仿真部分
    experiment_text = locate_experiment_text(full_text)

    # 3. 抽取结构化 spec
    spec, spec_path = extract_simulation_spec(experiment_text)

    # 4. 生成代码项目
    project_dir = generate_code_project(spec)

    return {
        "spec": spec,
        "spec_path": spec_path,
        "project_dir": project_dir,
        "run_status": "not_run_yet",
    }
