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
