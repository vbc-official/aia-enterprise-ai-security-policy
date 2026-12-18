# Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty

> **Nhóm chuyên môn:** AI Agent, Tự động hóa & BI Dữ liệu | **Kho độc lập:** `vbc-official/aia-enterprise-ai-security-policy` | **Giấy phép:** MIT

Soạn thảo Quy chế sử dụng AI (Acceptable Use Policy), bảng phân loại dữ liệu theo 4 cấp độ (Công khai, Nội bộ, Mật, Tuyệt mật), quy trình ẩn danh dữ liệu (PII Redaction) trước khi đưa vào công cụ AI và cơ chế kiểm soát Shadow AI trong doanh nghiệp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhân viên tự ý dán hợp đồng, bảng lương, mã nguồn, danh sách khách hàng lên các công cụ AI miễn phí bên ngoài (Shadow AI) mà không có quy định kiểm soát.
- Ban lãnh đạo muốn khuyến khích ứng dụng AI tăng năng suất nhưng cần khung pháp lý nội bộ rõ ràng để bảo vệ bí mật kinh doanh và dữ liệu cá nhân.
- Doanh nghiệp chuẩn bị ký hợp đồng với khách hàng lớn hoặc kiểm toán an toàn thông tin (ISO 27001 / Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP) yêu cầu có chính sách quản trị AI.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `aia-enterprise-ai-security-policy` để thực hiện: Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP (dữ liệu cá nhân cơ bản và dữ liệu cá nhân nhạy cảm) tại Việt Nam.
- Khung quản trị rủi ro AI (NIST AI RMF) và tiêu chuẩn an toàn thông tin ISO/IEC 27001 / ISO/IEC 42001.
- Quy tắc phân biệt điều khoản bản quyền và đào tạo dữ liệu giữa tài khoản AI cá nhân miễn phí (Free/Consumer) và tài khoản doanh nghiệp (Enterprise/Zero Data Retention API).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Đặc thù ngành & Loại dữ liệu sở hữu** | Ngành nghề (Tài chính, Y tế, Luật, TMĐT, Phần mềm) và các loại tài liệu nhạy cảm thường xuyên xử lý. |
| **Danh sách công cụ AI đang được sử dụng** | Các công cụ chính thức công ty cấp phép và các công cụ nhân viên đang tự dùng. |
| **Cơ cấu phê duyệt & Kênh báo cáo sự cố** | Bộ phận phụ trách (IT Security, Pháp chế, HR) và quy trình xử lý khi xảy ra rò rỉ. |
| **Mục tiêu triển khai** | Ban hành quy chế cho toàn công ty, phòng ban kỹ thuật hay nhà cung cấp bên ngoài. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Đặc thù ngành & Loại dữ liệu sở hữu": "<Ngành nghề (Tài chính, Y tế, Luật, TMĐT, Phần mề>",
  "Danh sách công cụ AI đang được sử dụng": "<Các công cụ chính thức công ty cấp phép và các c>",
  "Cơ cấu phê duyệt & Kênh báo cáo sự cố": "<Bộ phận phụ trách (IT Security, Pháp chế, HR) và>",
  "Mục tiêu triển khai": "<Ban hành quy chế cho toàn công ty, phòng ban kỹ >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân loại dữ liệu thành 4 cấp độ và lập ma trận cho phép
  - Định nghĩa rõ 4 mức dữ liệu: Mức 1 (Công khai), Mức 2 (Nội bộ thông thường), Mức 3 (Mật - hợp đồng, báo cáo tài chính, chiến lược), Mức 4 (Tuyệt mật / PII nhạy cảm / Mã nguồn lõi / Bí mật công nghệ).
  - Lập ma trận ánh xạ từng mức dữ liệu với loại công cụ AI được phép dùng (Công cụ công cộng miễn phí chỉ dùng Mức 1; Tài khoản Enterprise có Zero Data Retention dùng Mức 2-3; Mức 4 cấm đưa ra ngoài hoặc chỉ chạy mô hình nội bộ On-premise).

### Bước 2: Thiết lập quy tắc Ẩn danh dữ liệu (Data Sanitization / PII Redaction)
  - Hướng dẫn nhân viên quy trình thay thế tên thật, SĐT, CCCD, số tài khoản, tên khách hàng bằng mã giả ([KHACH_HANG_A], [SO_TIEN_X]) trước khi hỏi AI.
  - Với hệ thống kỹ thuật kết nối API, triển khai middleware tự động phát hiện và che PII (Regex + NER) trước khi gửi prompt ra ngoài.

### Bước 3: Quy định trách nhiệm kiểm chứng đầu ra và bản quyền
  - Quy định nguyên tắc 'Human Accountability': nhân viên chịu trách nhiệm cuối cùng về mọi nội dung, số liệu, code do AI tạo ra trước khi gửi khách hàng hoặc đưa lên production.
  - Cấm sử dụng đầu ra AI cho các quyết định pháp lý, y tế, tài chính trọng yếu mà chưa có chuyên gia chuyên môn rà soát.

### Bước 4: Quản trị Shadow AI và quy trình cấp phép công cụ mới
  - Thay vì cấm đoán cực đoan gây lách luật, cung cấp danh sách công cụ AI đã được công ty kiểm duyệt và cấp tài khoản tập trung (Approved AI Tools).
  - Thiết lập biểu mẫu đăng ký nhanh cho nhân viên/phòng ban đề xuất dùng công cụ AI mới để IT/Pháp chế thẩm định điều khoản bảo mật trong 3-5 ngày.

### Bước 5: Đào tạo thực hành, ký cam kết và kiểm tra định kỳ
  - Tổ chức buổi phổ biến kèm 5 tình huống thực tế (Nên làm / Không nên làm) theo từng phòng ban (HR, Sales, Kế toán, Tech).
  - Tích hợp điều khoản tuân thủ AI vào sổ tay nhân viên và rà soát lại danh sách công cụ được cấp phép mỗi 6 tháng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc Đèn giao thông dữ liệu: Xanh (Mức 1-2 trên tài khoản Enterprise), Vàng (Mức 3 phải ẩn danh PII trước khi nhập), Đỏ (Mức 4 cấm tuyệt đối đưa lên đám mây công cộng).
- Điều kiện tiên quyết khi ký dịch vụ AI bên thứ ba: Bắt buộc có cam kết Zero Data Retention / No Training on Customer Data trong hợp đồng hoặc API Terms.
- Quy tắc 3 bước kiểm tra trước khi gửi: Đã xóa PII chưa? Công cụ này có được công ty duyệt chưa? Nội dung đầu ra đã được người thật kiểm chứng chưa?

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ban hành lệnh cấm hoàn toàn mọi công cụ AI khiến nhân viên chuyển sang dùng tài khoản cá nhân trên điện thoại riêng (Shadow AI), làm mất kiểm soát hoàn toàn.
- [!] Viết quy chế quá trừu tượng bằng thuật ngữ luật khiến nhân viên không biết file Excel khách hàng thuộc mức mật nào.
- [!] Quên kiểm tra quyền truy cập của các plugin/extension AI trình duyệt có khả năng đọc toàn bộ nội dung tab hoặc email.

### Checklist đầu ra bắt buộc
- [ ] Văn bản Quy chế sử dụng AI an toàn trong doanh nghiệp (Acceptable Use Policy) hoàn chỉnh.
- [ ] Bảng phân loại dữ liệu 4 cấp độ kèm Ma trận công cụ AI được phép sử dụng.
- [ ] Hướng dẫn thực hành ẩn danh dữ liệu (PII Masking Cheat Sheet) cho các phòng ban.
- [ ] Quy trình xử lý sự cố rò rỉ dữ liệu qua AI và biểu mẫu thẩm định công cụ AI mới.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/aia-enterprise-ai-security-policy.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\aia-enterprise-ai-security-policy` (Windows) hoặc `~/.gemini/config/plugins/aia-enterprise-ai-security-policy` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/aia-enterprise-ai-security-policy/` vào `.agents/skills/aia-enterprise-ai-security-policy` hoặc `.claude/skills/aia-enterprise-ai-security-policy`.

### Cấu trúc tệp trong Repository
```text
aia-enterprise-ai-security-policy/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/aia-enterprise-ai-security-policy/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
