<#
.SYNOPSIS
PowerShell runner for standalone skill repository aia-enterprise-ai-security-policy.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/aia-enterprise-ai-security-policy'
)

$ErrorActionPreference = 'Stop'
$SkillId = '461'
$SkillSlug = 'aia-enterprise-ai-security-policy'
$RepoUrl = 'https://github.com/vbc-official/aia-enterprise-ai-security-policy.git'

$RequiredInputs = @(
    @{ Field = 'Đặc thù ngành & Loại dữ liệu sở hữu'; Detail = 'Ngành nghề (Tài chính, Y tế, Luật, TMĐT, Phần mềm) và các loại tài liệu nhạy cảm thường xuyên xử lý.' },
    @{ Field = 'Danh sách công cụ AI đang được sử dụng'; Detail = 'Các công cụ chính thức công ty cấp phép và các công cụ nhân viên đang tự dùng.' },
    @{ Field = 'Cơ cấu phê duyệt & Kênh báo cáo sự cố'; Detail = 'Bộ phận phụ trách (IT Security, Pháp chế, HR) và quy trình xử lý khi xảy ra rò rỉ.' },
    @{ Field = 'Mục tiêu triển khai'; Detail = 'Ban hành quy chế cho toàn công ty, phòng ban kỹ thuật hay nhà cung cấp bên ngoài.' }
)
$Checklist = @(
    'Văn bản Quy chế sử dụng AI an toàn trong doanh nghiệp (Acceptable Use Policy) hoàn chỉnh.',
    'Bảng phân loại dữ liệu 4 cấp độ kèm Ma trận công cụ AI được phép sử dụng.',
    'Hướng dẫn thực hành ẩn danh dữ liệu (PII Masking Cheat Sheet) cho các phòng ban.',
    'Quy trình xử lý sự cố rò rỉ dữ liệu qua AI và biểu mẫu thẩm định công cụ AI mới.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Quy chế sử dụng AI an toàn, chống rò rỉ dữ liệu bí mật công ty'
            Category = 'AI Agent, Tự động hóa & BI Dữ liệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
