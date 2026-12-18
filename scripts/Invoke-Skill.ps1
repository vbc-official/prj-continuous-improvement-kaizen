<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-continuous-improvement-kaizen.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-continuous-improvement-kaizen'
)

$ErrorActionPreference = 'Stop'
$SkillId = '447'
$SkillSlug = 'prj-continuous-improvement-kaizen'
$RepoUrl = 'https://github.com/vbc-official/prj-continuous-improvement-kaizen.git'

$RequiredInputs = @(
    @{ Field = 'Cycle Scope & Metrics'; Detail = 'Project/sprint timeframe plus objective metrics (cycle time, defects, missed SLAs).' },
    @{ Field = 'Participant Group'; Detail = 'Core team members who executed the work (typically 4-10 people).' },
    @{ Field = 'Prior Retro Actions'; Detail = 'Status of improvement experiments committed in the last retrospective.' },
    @{ Field = 'Session Format'; Detail = '45-60 minute live or async-hybrid retrospective format.' }
)
$Checklist = @(
    'Retrospective Board summary (data snapshot, clustered themes, vote counts).',
    'Root-cause notes (5-Whys) for top 1-2 friction points.',
    '1-2 Kaizen Experiment cards logged in the active team tracker with owners and review dates.',
    'Prior-retro action closure log.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Running Lightweight Operational Retrospectives and Process Kaizen'
            Category = 'Operations, Projects & Leadership'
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
