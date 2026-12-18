# Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-einvoice-3way-reconciliation` | **Giấy phép:** MIT

Thực hiện đối soát 3 chiều định kỳ giữa Dữ liệu Cổng Hóa đơn điện tử (hoadondientu.gdt.gov.vn), Sổ kế toán chi tiết (TK 511, 133, 3331) và Tờ khai 01/GTGT để phát hiện sớm hóa đơn bỏ sót, hóa đơn rủi ro hoặc chênh lệch số liệu.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trước khi bấm nút nộp Tờ khai 01/GTGT hàng tháng/quý nhằm đảm bảo không bỏ sót hóa đơn đầu ra hoặc đầu vào.
- Cuối năm tài chính cần đối chiếu tổng doanh thu và thuế GTGT cả năm giữa Cổng HĐĐT, Sổ cái và Tờ khai thuế.
- Khi doanh nghiệp nhận được thông báo cảnh báo của cơ quan thuế về lệch dữ liệu hóa đơn hoặc hóa đơn từ nhà cung cấp rủi ro.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-einvoice-3way-reconciliation` để thực hiện: Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Hệ thống đối chiếu tự động dữ liệu Hóa đơn điện tử (Cổng HĐĐT Tổng cục Thuế) với Tờ khai 01/GTGT.
- Luật Quản lý thuế 108/2025/QH15 về nghĩa vụ kê khai trung thực, chính xác và tự kiểm tra đối chiếu dữ liệu điện tử.
- Quy định về quản lý rủi ro hóa đơn điện tử và danh sách doanh nghiệp ngừng hoạt động / bỏ địa chỉ kinh doanh.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **File Excel xuất từ Cổng HĐĐT** | Danh sách toàn bộ hóa đơn mua vào và bán ra tải từ trang hoadondientu.gdt.gov.vn trong kỳ. |
| **Sổ chi tiết kế toán** | Sổ chi tiết TK 511 (doanh thu), TK 33311 (VAT đầu ra), TK 1331 (VAT đầu vào) từ phần mềm kế toán. |
| **Tờ khai 01/GTGT dự thảo/đã nộp** | Số liệu các chỉ tiêu [23], [24], [25], [26] đến [35] trên phần mềm HTKK hoặc eTax. |
| **Danh sách hóa đơn điều chỉnh/thay thế** | Các hóa đơn có trạng thái bị thay thế, bị điều chỉnh hoặc đã hủy trên Cổng HĐĐT. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "File Excel xuất từ Cổng HĐĐT": "<Danh sách toàn bộ hóa đơn mua vào và bán ra tải >",
  "Sổ chi tiết kế toán": "<Sổ chi tiết TK 511 (doanh thu), TK 33311 (VAT đầ>",
  "Tờ khai 01/GTGT dự thảo/đã nộp": "<Số liệu các chỉ tiêu [23], [24], [25], [26] đến >",
  "Danh sách hóa đơn điều chỉnh/thay thế": "<Các hóa đơn có trạng thái bị thay thế, bị điều c>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn hóa và làm sạch dữ liệu từ 3 nguồn
  - Tải toàn bộ hóa đơn mua vào (gồm cả hóa đơn máy tính tiền) và bán ra từ Cổng HĐĐT theo ngày lập trong kỳ.
  - Lọc bỏ các hóa đơn có trạng thái 'Đã hủy' hoặc 'Bị thay thế' khi tính tổng hợp hợp lệ, giữ lại mã tham chiếu để kiểm tra chéo.

### Bước 2: Đối soát chiều 1: Cổng HĐĐT vs Sổ kế toán
  - Khớp nối theo khóa duy nhất (Ký hiệu hóa đơn + Số hóa đơn + MST đối tác) giữa file Cổng HĐĐT và sổ kế toán.
  - Xác định danh sách hóa đơn có trên Cổng nhưng chưa hạch toán (thường là hóa đơn đầu vào quên nhập hoặc hóa đơn bán ra xuất nhầm).

### Bước 3: Đối soát chiều 2: Sổ kế toán vs Tờ khai 01/GTGT
  - So sánh tổng doanh thu chưa thuế theo từng thuế suất trên TK 511 với các chỉ tiêu [26], [29], [30], [32], [32a] trên 01/GTGT.
  - So sánh tổng thuế đầu vào trên TK 1331 với chỉ tiêu [24] và [25] (kiểm tra các hóa đơn không đủ điều kiện khấu trừ >= 5 triệu trả tiền mặt).

### Bước 4: Đối soát chiều 3: Cổng HĐĐT vs Tờ khai 01/GTGT & Lọc rủi ro
  - Giải trình các khoản chênh lệch hợp lệ (ví dụ: doanh thu tài chính/chuyển nhượng BĐS, hóa đơn bỏ sót kỳ trước kê khai kỳ này, hóa đơn đầu vào không khấu trừ).
  - Kiểm tra trạng thái MST của tất cả nhà cung cấp có hóa đơn đầu vào trong kỳ để kịp thời phát hiện hóa đơn rủi ro.

### Bước 5: Lập Biên bản đối soát 3 chiều và xử lý chênh lệch
  - Lập bảng tổng hợp chênh lệch 3 chiều kèm nguyên nhân và phương án xử lý (hạch toán bổ sung hoặc kê khai bổ sung 01/KHBS).
  - Lưu trữ biên bản đối soát vào bộ hồ sơ thuế định kỳ hàng tháng/quý.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Khóa đối chiếu chuẩn: Key = Upper(KyHieuHoaDon) + '_' + SoHoaDon + '_' + MST_DoiTac.
- Chênh lệch hợp lệ = Doanh thu trên Sổ 511 - Doanh thu trên 01/GTGT (ví dụ doanh thu nội bộ, hàng biếu tặng, hoặc lệch kỳ nghiệm thu).
- Mọi hóa đơn trạng thái 'Bị thay thế' trên Cổng HĐĐT phải có giá trị kê khai bằng 0, chỉ kê khai hóa đơn thay thế.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Không tải riêng mục 'Hóa đơn khởi tạo từ máy tính tiền' trên Cổng HĐĐT dẫn đến thiếu sót hóa đơn chi phí tiếp khách, xăng xe, ăn uống.
- [!] Hạch toán trùng cả hóa đơn gốc bị thay thế và hóa đơn thay thế trên sổ kế toán.
- [!] Bỏ qua việc kiểm tra hóa đơn bán ra bị lệch ngày lập và ngày ký số cuối tháng/cuối quý.

### Checklist đầu ra bắt buộc
- [ ] Bảng đối soát 3 chiều chi tiết theo từng số hóa đơn (đầu ra và đầu vào).
- [ ] Danh sách hóa đơn chênh lệch chưa khớp giữa Cổng HĐĐT, Sổ sách và Tờ khai.
- [ ] Báo cáo rà soát trạng thái MST nhà cung cấp (phát hiện DN bỏ địa chỉ kinh doanh).
- [ ] Biên bản giải trình các khoản chênh lệch hợp lệ phục vụ kiểm tra thuế.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-einvoice-3way-reconciliation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-einvoice-3way-reconciliation` (Windows) hoặc `~/.gemini/config/plugins/tax-einvoice-3way-reconciliation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-einvoice-3way-reconciliation/` vào `.agents/skills/tax-einvoice-3way-reconciliation` hoặc `.claude/skills/tax-einvoice-3way-reconciliation`.

### Cấu trúc tệp trong Repository
```text
tax-einvoice-3way-reconciliation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-einvoice-3way-reconciliation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
