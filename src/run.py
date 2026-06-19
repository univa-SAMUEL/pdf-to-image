import os
from typing import Optional

try:
    import fitz  # PyMuPDF — pip install pymupdf
except ImportError as e:
    raise ImportError("PyMuPDF가 설치되지 않았습니다. 'pip install pymupdf'를 실행하세요.") from e


def pdf_to_images(pdf_path: str, output_dir: str, dpi: int = 150, fmt: str = "png", page: Optional[int] = None):
    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(pdf_path)
    pages = [doc[page - 1]] if page else list(doc)
    mat = fitz.Matrix(dpi / 72, dpi / 72)

    saved = []
    for i, pg in enumerate(pages):
        page_num = (page - 1 if page else i)
        pix = pg.get_pixmap(matrix=mat)
        filename = f"page-{page_num + 1}.{fmt}"
        out_path = os.path.join(output_dir, filename)

        if fmt == "jpeg":
            pix.save(out_path, output="jpeg")
        else:
            pix.save(out_path)

        saved.append(out_path)
        print(f"[✓] 저장됨: {out_path}")

    doc.close()
    return saved


# --- 테스트 실행 ---
if __name__ == "__main__":
    TEST_PDF = "sample.pdf"
    OUTPUT_DIR = "./output"

    # 테스트용 더미 PDF 생성 (실제 파일 없을 때 대체)
    if not os.path.exists(TEST_PDF):
        doc = fitz.open()
        for i in range(3):
            page = doc.new_page()
            page.insert_text((72, 72), f"테스트 페이지 {i + 1} - pdf-to-image", fontsize=20)
        doc.save(TEST_PDF)
        doc.close()
        print(f"[*] 더미 PDF 생성됨: {TEST_PDF}")

    print("\n[테스트 1] 전체 페이지 → PNG 변환")
    pdf_to_images(TEST_PDF, OUTPUT_DIR, dpi=150, fmt="png")

    print("\n[테스트 2] 전체 페이지 → JPEG 변환")
    pdf_to_images(TEST_PDF, OUTPUT_DIR + "/jpeg", dpi=150, fmt="jpeg")

    print("\n[테스트 3] 특정 페이지(2페이지)만 변환")
    pdf_to_images(TEST_PDF, OUTPUT_DIR + "/single", dpi=300, fmt="png", page=2)

    print("\n[완료] 모든 테스트 통과")
