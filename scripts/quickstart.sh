#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="461"
SKILL_SLUG="aia-enterprise-ai-security-policy"
REPO_URL="https://github.com/vbc-official/aia-enterprise-ai-security-policy.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Đặc thù ngành & Loại dữ liệu sở hữu" "Ngành nghề (Tài chính, Y tế, Luật, TMĐT, Phần mềm) và các loại tài liệu nhạy cảm thường xuyên xử lý."
  printf '  - %s: %s\n' "Danh sách công cụ AI đang được sử dụng" "Các công cụ chính thức công ty cấp phép và các công cụ nhân viên đang tự dùng."
  printf '  - %s: %s\n' "Cơ cấu phê duyệt & Kênh báo cáo sự cố" "Bộ phận phụ trách (IT Security, Pháp chế, HR) và quy trình xử lý khi xảy ra rò rỉ."
  printf '  - %s: %s\n' "Mục tiêu triển khai" "Ban hành quy chế cho toàn công ty, phòng ban kỹ thuật hay nhà cung cấp bên ngoài."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Văn bản Quy chế sử dụng AI an toàn trong doanh nghiệp (Acceptable Use Policy) hoàn chỉnh."
  printf '%s\n' "2. [ ] Bảng phân loại dữ liệu 4 cấp độ kèm Ma trận công cụ AI được phép sử dụng."
  printf '%s\n' "3. [ ] Hướng dẫn thực hành ẩn danh dữ liệu (PII Masking Cheat Sheet) cho các phòng ban."
  printf '%s\n' "4. [ ] Quy trình xử lý sự cố rò rỉ dữ liệu qua AI và biểu mẫu thẩm định công cụ AI mới."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
