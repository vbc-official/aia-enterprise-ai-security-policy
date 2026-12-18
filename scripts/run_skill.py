#!/usr/bin/env python3
"""Python runner and input validator for aia-enterprise-ai-security-policy."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "461",
  "slug": "aia-enterprise-ai-security-policy",
  "title": "Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty",
  "description": "Soạn thảo Quy chế sử dụng AI (Acceptable Use Policy), bảng phân loại dữ liệu theo 4 cấp độ (Công khai, Nội bộ, Mật, Tuyệt mật), quy trình ẩn danh dữ liệu (PII Redaction) trước khi đưa vào công cụ AI và cơ chế kiểm soát Shadow AI trong doanh nghiệp.",
  "category": "AI Agent, Tự động hóa & BI Dữ liệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Đặc thù ngành & Loại dữ liệu sở hữu",
      "detail": "Ngành nghề (Tài chính, Y tế, Luật, TMĐT, Phần mềm) và các loại tài liệu nhạy cảm thường xuyên xử lý."
    },
    {
      "field": "Danh sách công cụ AI đang được sử dụng",
      "detail": "Các công cụ chính thức công ty cấp phép và các công cụ nhân viên đang tự dùng."
    },
    {
      "field": "Cơ cấu phê duyệt & Kênh báo cáo sự cố",
      "detail": "Bộ phận phụ trách (IT Security, Pháp chế, HR) và quy trình xử lý khi xảy ra rò rỉ."
    },
    {
      "field": "Mục tiêu triển khai",
      "detail": "Ban hành quy chế cho toàn công ty, phòng ban kỹ thuật hay nhà cung cấp bên ngoài."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại dữ liệu thành 4 cấp độ và lập ma trận cho phép",
      "actions": [
        "Định nghĩa rõ 4 mức dữ liệu: Mức 1 (Công khai), Mức 2 (Nội bộ thông thường), Mức 3 (Mật - hợp đồng, báo cáo tài chính, chiến lược), Mức 4 (Tuyệt mật / PII nhạy cảm / Mã nguồn lõi / Bí mật công nghệ).",
        "Lập ma trận ánh xạ từng mức dữ liệu với loại công cụ AI được phép dùng (Công cụ công cộng miễn phí chỉ dùng Mức 1; Tài khoản Enterprise có Zero Data Retention dùng Mức 2-3; Mức 4 cấm đưa ra ngoài hoặc chỉ chạy mô hình nội bộ On-premise)."
      ]
    },
    {
      "stepTitle": "Thiết lập quy tắc Ẩn danh dữ liệu (Data Sanitization / PII Redaction)",
      "actions": [
        "Hướng dẫn nhân viên quy trình thay thế tên thật, SĐT, CCCD, số tài khoản, tên khách hàng bằng mã giả ([KHACH_HANG_A], [SO_TIEN_X]) trước khi hỏi AI.",
        "Với hệ thống kỹ thuật kết nối API, triển khai middleware tự động phát hiện và che PII (Regex + NER) trước khi gửi prompt ra ngoài."
      ]
    },
    {
      "stepTitle": "Quy định trách nhiệm kiểm chứng đầu ra và bản quyền",
      "actions": [
        "Quy định nguyên tắc 'Human Accountability': nhân viên chịu trách nhiệm cuối cùng về mọi nội dung, số liệu, code do AI tạo ra trước khi gửi khách hàng hoặc đưa lên production.",
        "Cấm sử dụng đầu ra AI cho các quyết định pháp lý, y tế, tài chính trọng yếu mà chưa có chuyên gia chuyên môn rà soát."
      ]
    },
    {
      "stepTitle": "Quản trị Shadow AI và quy trình cấp phép công cụ mới",
      "actions": [
        "Thay vì cấm đoán cực đoan gây lách luật, cung cấp danh sách công cụ AI đã được công ty kiểm duyệt và cấp tài khoản tập trung (Approved AI Tools).",
        "Thiết lập biểu mẫu đăng ký nhanh cho nhân viên/phòng ban đề xuất dùng công cụ AI mới để IT/Pháp chế thẩm định điều khoản bảo mật trong 3-5 ngày."
      ]
    },
    {
      "stepTitle": "Đào tạo thực hành, ký cam kết và kiểm tra định kỳ",
      "actions": [
        "Tổ chức buổi phổ biến kèm 5 tình huống thực tế (Nên làm / Không nên làm) theo từng phòng ban (HR, Sales, Kế toán, Tech).",
        "Tích hợp điều khoản tuân thủ AI vào sổ tay nhân viên và rà soát lại danh sách công cụ được cấp phép mỗi 6 tháng."
      ]
    }
  ],
  "rules": [
    "Quy tắc Đèn giao thông dữ liệu: Xanh (Mức 1-2 trên tài khoản Enterprise), Vàng (Mức 3 phải ẩn danh PII trước khi nhập), Đỏ (Mức 4 cấm tuyệt đối đưa lên đám mây công cộng).",
    "Điều kiện tiên quyết khi ký dịch vụ AI bên thứ ba: Bắt buộc có cam kết Zero Data Retention / No Training on Customer Data trong hợp đồng hoặc API Terms.",
    "Quy tắc 3 bước kiểm tra trước khi gửi: Đã xóa PII chưa? Công cụ này có được công ty duyệt chưa? Nội dung đầu ra đã được người thật kiểm chứng chưa?"
  ],
  "pitfalls": [
    "Ban hành lệnh cấm hoàn toàn mọi công cụ AI khiến nhân viên chuyển sang dùng tài khoản cá nhân trên điện thoại riêng (Shadow AI), làm mất kiểm soát hoàn toàn.",
    "Viết quy chế quá trừu tượng bằng thuật ngữ luật khiến nhân viên không biết file Excel khách hàng thuộc mức mật nào.",
    "Quên kiểm tra quyền truy cập của các plugin/extension AI trình duyệt có khả năng đọc toàn bộ nội dung tab hoặc email."
  ],
  "checklist": [
    "Văn bản Quy chế sử dụng AI an toàn trong doanh nghiệp (Acceptable Use Policy) hoàn chỉnh.",
    "Bảng phân loại dữ liệu 4 cấp độ kèm Ma trận công cụ AI được phép sử dụng.",
    "Hướng dẫn thực hành ẩn danh dữ liệu (PII Masking Cheat Sheet) cho các phòng ban.",
    "Quy trình xử lý sự cố rò rỉ dữ liệu qua AI và biểu mẫu thẩm định công cụ AI mới."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
