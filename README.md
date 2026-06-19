# pdf-to-image

PDF 파일을 이미지(PNG/JPEG)로 변환하는 도구입니다.

## 기능

- PDF 페이지를 고해상도 이미지로 변환
- 단일 페이지 또는 전체 페이지 일괄 변환
- PNG, JPEG 등 다양한 출력 포맷 지원
- 해상도(DPI) 및 품질 설정 가능

## 변환 플로우

```mermaid
flowchart TD
    A([📄 PDF 파일 입력]) --> B[옵션 파싱\n--page / --dpi / --format]
    B --> C{페이지 범위}
    C -- 전체 --> D[전체 페이지 목록 추출]
    C -- 특정 페이지 --> E[해당 페이지만 선택]
    D --> F[페이지 렌더링\nDPI 적용]
    E --> F
    F --> G{출력 포맷}
    G -- PNG --> H[PNG 인코딩]
    G -- JPEG --> I[JPEG 인코딩\n품질 압축]
    H --> J[파일 저장\n./output/page-N.png]
    I --> J
    J --> K{다음 페이지?}
    K -- Yes --> F
    K -- No --> L([✅ 변환 완료])
```

## 설치

```bash
npm install
```

## 사용법

```bash
# PDF 전체 페이지를 이미지로 변환
node index.js input.pdf --output ./images

# 특정 페이지만 변환
node index.js input.pdf --page 1 --format png

# 해상도 지정
node index.js input.pdf --dpi 300
```

## 옵션

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--output` | 출력 디렉토리 경로 | `./output` |
| `--format` | 이미지 형식 (`png`, `jpeg`) | `png` |
| `--dpi` | 해상도 | `150` |
| `--page` | 변환할 페이지 번호 (미지정 시 전체) | - |

## 라이선스

MIT
