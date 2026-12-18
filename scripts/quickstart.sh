#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="033"
SKILL_SLUG="tax-einvoice-3way-reconciliation"
REPO_URL="https://github.com/vbc-official/tax-einvoice-3way-reconciliation.git"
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
  printf '  - %s: %s\n' "File Excel xuất từ Cổng HĐĐT" "Danh sách toàn bộ hóa đơn mua vào và bán ra tải từ trang hoadondientu.gdt.gov.vn trong kỳ."
  printf '  - %s: %s\n' "Sổ chi tiết kế toán" "Sổ chi tiết TK 511 (doanh thu), TK 33311 (VAT đầu ra), TK 1331 (VAT đầu vào) từ phần mềm kế toán."
  printf '  - %s: %s\n' "Tờ khai 01/GTGT dự thảo/đã nộp" "Số liệu các chỉ tiêu [23], [24], [25], [26] đến [35] trên phần mềm HTKK hoặc eTax."
  printf '  - %s: %s\n' "Danh sách hóa đơn điều chỉnh/thay thế" "Các hóa đơn có trạng thái bị thay thế, bị điều chỉnh hoặc đã hủy trên Cổng HĐĐT."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng đối soát 3 chiều chi tiết theo từng số hóa đơn (đầu ra và đầu vào)."
  printf '%s\n' "2. [ ] Danh sách hóa đơn chênh lệch chưa khớp giữa Cổng HĐĐT, Sổ sách và Tờ khai."
  printf '%s\n' "3. [ ] Báo cáo rà soát trạng thái MST nhà cung cấp (phát hiện DN bỏ địa chỉ kinh doanh)."
  printf '%s\n' "4. [ ] Biên bản giải trình các khoản chênh lệch hợp lệ phục vụ kiểm tra thuế."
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
