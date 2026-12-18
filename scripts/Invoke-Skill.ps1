<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-einvoice-3way-reconciliation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-einvoice-3way-reconciliation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '033'
$SkillSlug = 'tax-einvoice-3way-reconciliation'
$RepoUrl = 'https://github.com/vbc-official/tax-einvoice-3way-reconciliation.git'

$RequiredInputs = @(
    @{ Field = 'File Excel xuất từ Cổng HĐĐT'; Detail = 'Danh sách toàn bộ hóa đơn mua vào và bán ra tải từ trang hoadondientu.gdt.gov.vn trong kỳ.' },
    @{ Field = 'Sổ chi tiết kế toán'; Detail = 'Sổ chi tiết TK 511 (doanh thu), TK 33311 (VAT đầu ra), TK 1331 (VAT đầu vào) từ phần mềm kế toán.' },
    @{ Field = 'Tờ khai 01/GTGT dự thảo/đã nộp'; Detail = 'Số liệu các chỉ tiêu [23], [24], [25], [26] đến [35] trên phần mềm HTKK hoặc eTax.' },
    @{ Field = 'Danh sách hóa đơn điều chỉnh/thay thế'; Detail = 'Các hóa đơn có trạng thái bị thay thế, bị điều chỉnh hoặc đã hủy trên Cổng HĐĐT.' }
)
$Checklist = @(
    'Bảng đối soát 3 chiều chi tiết theo từng số hóa đơn (đầu ra và đầu vào).',
    'Danh sách hóa đơn chênh lệch chưa khớp giữa Cổng HĐĐT, Sổ sách và Tờ khai.',
    'Báo cáo rà soát trạng thái MST nhà cung cấp (phát hiện DN bỏ địa chỉ kinh doanh).',
    'Biên bản giải trình các khoản chênh lệch hợp lệ phục vụ kiểm tra thuế.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Đối soát 3 chiều Sổ kế toán - Cổng HĐĐT - Tờ khai 01/GTGT'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
