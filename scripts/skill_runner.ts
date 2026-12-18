import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
