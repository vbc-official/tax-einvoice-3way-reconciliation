#!/usr/bin/env python3
"""Python runner and input validator for tax-einvoice-3way-reconciliation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "033",
  "slug": "tax-einvoice-3way-reconciliation",
  "title": "Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT",
  "description": "Thực hiện đối soát 3 chiều định kỳ giữa Dữ liệu Cổng Hóa đơn điện tử (hoadondientu.gdt.gov.vn), Sổ kế toán chi tiết (TK 511, 133, 3331) và Tờ khai 01/GTGT để phát hiện sớm hóa đơn bỏ sót, hóa đơn rủi ro hoặc chênh lệch số liệu.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "File Excel xuất từ Cổng HĐĐT",
      "detail": "Danh sách toàn bộ hóa đơn mua vào và bán ra tải từ trang hoadondientu.gdt.gov.vn trong kỳ."
    },
    {
      "field": "Sổ chi tiết kế toán",
      "detail": "Sổ chi tiết TK 511 (doanh thu), TK 33311 (VAT đầu ra), TK 1331 (VAT đầu vào) từ phần mềm kế toán."
    },
    {
      "field": "Tờ khai 01/GTGT dự thảo/đã nộp",
      "detail": "Số liệu các chỉ tiêu [23], [24], [25], [26] đến [35] trên phần mềm HTKK hoặc eTax."
    },
    {
      "field": "Danh sách hóa đơn điều chỉnh/thay thế",
      "detail": "Các hóa đơn có trạng thái bị thay thế, bị điều chỉnh hoặc đã hủy trên Cổng HĐĐT."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa và làm sạch dữ liệu từ 3 nguồn",
      "actions": [
        "Tải toàn bộ hóa đơn mua vào (gồm cả hóa đơn máy tính tiền) và bán ra từ Cổng HĐĐT theo ngày lập trong kỳ.",
        "Lọc bỏ các hóa đơn có trạng thái 'Đã hủy' hoặc 'Bị thay thế' khi tính tổng hợp hợp lệ, giữ lại mã tham chiếu để kiểm tra chéo."
      ]
    },
    {
      "stepTitle": "Đối soát chiều 1: Cổng HĐĐT vs Sổ kế toán",
      "actions": [
        "Khớp nối theo khóa duy nhất (Ký hiệu hóa đơn + Số hóa đơn + MST đối tác) giữa file Cổng HĐĐT và sổ kế toán.",
        "Xác định danh sách hóa đơn có trên Cổng nhưng chưa hạch toán (thường là hóa đơn đầu vào quên nhập hoặc hóa đơn bán ra xuất nhầm)."
      ]
    },
    {
      "stepTitle": "Đối soát chiều 2: Sổ kế toán vs Tờ khai 01/GTGT",
      "actions": [
        "So sánh tổng doanh thu chưa thuế theo từng thuế suất trên TK 511 với các chỉ tiêu [26], [29], [30], [32], [32a] trên 01/GTGT.",
        "So sánh tổng thuế đầu vào trên TK 1331 với chỉ tiêu [24] và [25] (kiểm tra các hóa đơn không đủ điều kiện khấu trừ >= 5 triệu trả tiền mặt)."
      ]
    },
    {
      "stepTitle": "Đối soát chiều 3: Cổng HĐĐT vs Tờ khai 01/GTGT & Lọc rủi ro",
      "actions": [
        "Giải trình các khoản chênh lệch hợp lệ (ví dụ: doanh thu tài chính/chuyển nhượng BĐS, hóa đơn bỏ sót kỳ trước kê khai kỳ này, hóa đơn đầu vào không khấu trừ).",
        "Kiểm tra trạng thái MST của tất cả nhà cung cấp có hóa đơn đầu vào trong kỳ để kịp thời phát hiện hóa đơn rủi ro."
      ]
    },
    {
      "stepTitle": "Lập Biên bản đối soát 3 chiều và xử lý chênh lệch",
      "actions": [
        "Lập bảng tổng hợp chênh lệch 3 chiều kèm nguyên nhân và phương án xử lý (hạch toán bổ sung hoặc kê khai bổ sung 01/KHBS).",
        "Lưu trữ biên bản đối soát vào bộ hồ sơ thuế định kỳ hàng tháng/quý."
      ]
    }
  ],
  "rules": [
    "Khóa đối chiếu chuẩn: Key = Upper(KyHieuHoaDon) + '_' + SoHoaDon + '_' + MST_DoiTac.",
    "Chênh lệch hợp lệ = Doanh thu trên Sổ 511 - Doanh thu trên 01/GTGT (ví dụ doanh thu nội bộ, hàng biếu tặng, hoặc lệch kỳ nghiệm thu).",
    "Mọi hóa đơn trạng thái 'Bị thay thế' trên Cổng HĐĐT phải có giá trị kê khai bằng 0, chỉ kê khai hóa đơn thay thế."
  ],
  "pitfalls": [
    "Không tải riêng mục 'Hóa đơn khởi tạo từ máy tính tiền' trên Cổng HĐĐT dẫn đến thiếu sót hóa đơn chi phí tiếp khách, xăng xe, ăn uống.",
    "Hạch toán trùng cả hóa đơn gốc bị thay thế và hóa đơn thay thế trên sổ kế toán.",
    "Bỏ qua việc kiểm tra hóa đơn bán ra bị lệch ngày lập và ngày ký số cuối tháng/cuối quý."
  ],
  "checklist": [
    "Bảng đối soát 3 chiều chi tiết theo từng số hóa đơn (đầu ra và đầu vào).",
    "Danh sách hóa đơn chênh lệch chưa khớp giữa Cổng HĐĐT, Sổ sách và Tờ khai.",
    "Báo cáo rà soát trạng thái MST nhà cung cấp (phát hiện DN bỏ địa chỉ kinh doanh).",
    "Biên bản giải trình các khoản chênh lệch hợp lệ phục vụ kiểm tra thuế."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
